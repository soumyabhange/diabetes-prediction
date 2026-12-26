import { Link, Navigate, useLocation } from 'react-router-dom';
import { AlertTriangle, Info } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, ResponsiveContainer, Tooltip } from 'recharts';
import generatePDF from '../utils/generatePDF';
import { FIELDS, DISCLAIMER, LIMITATION, verdict, percent } from '../utils/fields';

export default function Result() {
  const { state: r } = useLocation();
  if (!r) return <Navigate to="/predict" replace />;
  const Icon = r.prediction === 1 ? AlertTriangle : Info;
  return (
    <div className="card medium">
      <h2 className={r.prediction === 1 ? 'warn' : 'ok'}><Icon /> {verdict(r.prediction)}</h2>
      <p>Model-predicted probability: <strong>{percent(r.probability)}</strong></p>
      {r.probability !== null && (
        <ResponsiveContainer width="100%" height={90}>
          <BarChart layout="vertical" data={[{ name: 'Model output', value: +(r.probability * 100).toFixed(1) }]}>
            <XAxis type="number" domain={[0, 100]} unit="%" /><YAxis type="category" dataKey="name" width={95} /><Tooltip />
            <Bar dataKey="value" fill="#0e7490" />
          </BarChart>
        </ResponsiveContainer>
      )}
      <table><tbody>{FIELDS.map((f) => <tr key={f.key}><td>{f.label}</td><td>{r.inputs[f.key]}</td></tr>)}</tbody></table>
      <div className="row">
        <button className="btn" onClick={() => generatePDF(r)}>Download PDF Report</button>
        <Link className="btn ghost" to="/predict">Back to Prediction</Link>
        <Link className="btn ghost" to="/dashboard">View Prediction History</Link>
      </div>
      <p className="note">{LIMITATION}</p>
    </div>
  );
}
