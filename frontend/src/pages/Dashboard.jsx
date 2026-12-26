import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { getHistory, getSession, logout, errorText } from '../services/api';
import { FIELDS, DISCLAIMER, verdict, percent, when } from '../utils/fields';

export default function Dashboard() {
  const navigate = useNavigate();
  const [items, setItems] = useState(null);
  const [error, setError] = useState('');
  useEffect(() => { getHistory().then(setItems).catch((e) => setError(errorText(e))); }, []);

  // Backend returns newest first; the chart reads oldest to newest
  const chart = (items || []).filter((i) => i.probability !== null)
    .map((i) => ({ date: when(i.created_at), value: +(i.probability * 100).toFixed(1) })).reverse();

  return (<>
    <h2>Welcome, {getSession()?.name}</h2>
    <div className="row">
      <Link className="btn" to="/predict">New prediction</Link>
      <button className="btn ghost" onClick={() => { logout(); navigate('/'); }}>Logout</button>
    </div>
    {error && <p className="error" role="alert">{error}</p>}
    {!items && !error && <p>Loading history…</p>}
    {items && (<>
      <p>Saved predictions: <strong>{items.length}</strong></p>
      {items.length === 0 && <p className="card">No predictions yet. Make your first one to see it here.</p>}
      {chart.length > 0 && (
        <div className="card"><h3>Model-predicted probability over time</h3>
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={chart}><XAxis dataKey="date" hide /><YAxis domain={[0, 100]} unit="%" /><Tooltip /><Line dataKey="value" stroke="#0e7490" strokeWidth={3} /></LineChart>
          </ResponsiveContainer>
        </div>
      )}
      {items.length > 0 && (
        <div className="card scroll"><h3>Recent predictions</h3>
          <table>
            <thead><tr><th>Date and time</th><th>Result</th><th>Probability</th>{FIELDS.map((f) => <th key={f.key}>{f.label}</th>)}</tr></thead>
            <tbody>{items.slice(0, 10).map((i) => (
              <tr key={i.id}><td>{when(i.created_at)}</td><td>{verdict(i.prediction)}</td><td>{percent(i.probability)}</td>{FIELDS.map((f) => <td key={f.key}>{i[f.key]}</td>)}</tr>
            ))}</tbody>
          </table>
        </div>
      )}
    </>)}
    <p className="note">{DISCLAIMER}</p>
  </>);
}
