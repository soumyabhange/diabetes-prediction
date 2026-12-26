// Shared by Login and Signup
import { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { login, signup, errorText } from '../services/api';

export default function AuthForm({ isSignup }) {
  const navigate = useNavigate();
  const { state, search } = useLocation();
  const [v, setV] = useState({ name: '', identifier: '', password: '', confirm: '' });
  const [show, setShow] = useState(false);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  const check = () => {
    const id = v.identifier.trim();
    if ((isSignup && !v.name.trim()) || !id || !v.password) return 'Fill in all fields.';
    if (id.includes('@') ? !/^\S+@\S+\.\S+$/.test(id) : !/^\+?\d{10,15}$/.test(id)) return 'Enter a valid email or phone number (10 to 15 digits).';
    if (isSignup && v.password.length < 8) return 'Use at least 8 characters for the password.';
    if (isSignup && v.password !== v.confirm) return 'Passwords do not match.';
  };

  const submit = async (e) => {
    e.preventDefault();
    const problem = check();
    if (problem) return setError(problem);
    setError(''); setBusy(true);
    try {
      const identifier = v.identifier.trim();
      if (isSignup) {
        await signup({ name: v.name.trim(), identifier, password: v.password });
        navigate('/login', { state: { created: true } });
      } else {
        await login(identifier, v.password);
        navigate('/predict');
      }
    } catch (err) { setError(errorText(err)); }
    setBusy(false);
  };

  const input = (key, label, type = 'text') => (
    <label>{label}
      <input type={type} value={v[key]} onChange={(e) => setV({ ...v, [key]: e.target.value })} />
    </label>
  );

  return (
    <form className="card narrow" key={String(isSignup)} onSubmit={submit} noValidate>
      <h2>{isSignup ? 'Create your account' : 'Log in'}</h2>
      {state?.created && <p className="note">Account created. Log in to continue.</p>}
      {search.includes('expired') && <p className="note">Your session expired. Log in again.</p>}
      {isSignup && input('name', 'Full name')}
      {input('identifier', 'Email address or phone number')}
      {input('password', 'Password', show ? 'text' : 'password')}
      {isSignup && input('confirm', 'Confirm password', show ? 'text' : 'password')}
      <label className="check"><input type="checkbox" checked={show} onChange={() => setShow(!show)} /> Show password</label>
      {error && <p className="error" role="alert">{error}</p>}
      <button className="btn" disabled={busy}>{busy ? 'Please wait…' : isSignup ? 'Sign Up' : 'Login'}</button>
      <p>{isSignup ? <Link to="/login">I already have an account</Link> : <Link to="/signup">Create an account</Link>} | <Link to="/">Back to Home</Link></p>
    </form>
  );
}
