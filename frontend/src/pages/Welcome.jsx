import { Link } from 'react-router-dom';
import { ClipboardList, BrainCircuit, FileDown } from 'lucide-react';
import { getSession } from '../services/api';
import { DISCLAIMER, LIMITATION } from '../utils/fields';

const features = [
  [ClipboardList, 'Easy health data entry', 'Five values, each with a short explanation.'],
  [BrainCircuit, 'Machine learning prediction', 'A trained model on our server reads your values.'],
  [FileDown, 'Downloadable prediction report', 'Save your result and inputs as a PDF.'],
];

export default function Welcome() {
  return (<>
    <section className="hero">
      <div>
        <h1>Understand Your Diabetes Risk with AI</h1>
        <p>


          
        </p>
        <div className="row">
          <Link className="btn" to={getSession() ? '/predict' : '/login'}>Get Started</Link>
          <Link className="btn ghost" to="/login">Login</Link>
          <Link className="btn ghost" to="/signup">Sign Up</Link>
        </div>
      </div>
      <svg viewBox="0 0 320 260" role="img" aria-label="Heart with a pulse line">
        <circle cx="160" cy="130" r="125" fill="#dff1fa" />
        <path d="M160 215C40 140 70 55 120 60c22 2 34 18 40 30 6-12 18-28 40-30 50-5 80 80-40 155z" fill="#0e7490" />
        <path d="M35 135h80l18-35 28 75 22-55 12 15h90" fill="none" stroke="#38bdf8" strokeWidth="8" strokeLinejoin="round" />
      </svg>
    </section>
    <h2>How it works</h2>
    <p>Create an account, enter five measurements, and the model returns a prediction you can review and download.</p>
    <div className="grid">
      {features.map(([Icon, title, text]) => <div className="card" key={title}><Icon /><h3>{title}</h3><p>{text}</p></div>)}
    </div>
    <p className="note">{DISCLAIMER} {LIMITATION}</p>
  </>);
}
