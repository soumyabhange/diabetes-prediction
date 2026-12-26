import axios from 'axios';
const BASE = import.meta.env.VITE_API_URL;
// 60s timeout: a sleeping free server can be slow to wake
const http = axios.create({ baseURL: BASE, timeout: 60000 });

// The session lasts until the tab closes. The password is never stored.
export const getSession = () => JSON.parse(sessionStorage.getItem('session') || 'null');
export const logout = () => sessionStorage.removeItem('session');

http.interceptors.request.use((config) => {
  if (!BASE) throw new Error('Backend not configured. Set VITE_API_URL in .env and restart.');
  const s = getSession();
  if (s) config.headers.Authorization = `Bearer ${s.token}`;
  return config;
});
// An expired token sends the user back to login
http.interceptors.response.use((r) => r, (err) => {
  if (err.response?.status === 401 && getSession()) { logout(); window.location.assign('/login?expired=1'); }
  return Promise.reject(err);
});
export const errorText = (e) =>
  e.response?.data?.error || (e.request ? 'Cannot reach the server. Check that the backend is running, then try again.' : e.message);

// ---- Change field names HERE if the backend uses different ones ----
const toRecord = (d) => ({ ...d, prediction: Number(d.prediction), probability: d.probability ?? null });

export async function login(identifier, password) {
  const { data } = await http.post('/api/auth/login', { identifier, password });
  if (!data.token) throw new Error('The server did not return a login token.');
  sessionStorage.setItem('session', JSON.stringify({ token: data.token, name: data.user?.name || 'there' }));
}
export const signup = (body) => http.post('/api/auth/signup', body);
export async function predict(inputs) {
  const { data } = await http.post('/api/predict', inputs);
  if (![0, 1].includes(data.prediction)) throw new Error('The server sent an unexpected prediction response.');
  return { ...toRecord(data), inputs, created_at: new Date().toISOString() };
}
export async function getHistory() {
  const { data } = await http.get('/api/history');
  if (!Array.isArray(data.history)) throw new Error('The server sent an unexpected history response.');
  return data.history.map(toRecord);
}
