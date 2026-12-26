import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { predict, errorText } from '../services/api';
import { FIELDS, DISCLAIMER } from '../utils/fields';

export default function Prediction() {
  const navigate = useNavigate();
  const [values, setValues] = useState({});
  const [errors, setErrors] = useState({});
  const [apiError, setApiError] = useState('');
  const [busy, setBusy] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    const bad = {}, inputs = {};
    FIELDS.forEach((f) => {
      const raw = values[f.key] ?? '', n = Number(raw);
      if (raw === '') bad[f.key] = 'Enter a value.';
      else if (n < f.min || n > f.max) bad[f.key] = `Enter a value from ${f.min} to ${f.max}.`;
      else if (f.step === 1 && !Number.isInteger(n)) bad[f.key] = 'Enter a whole number.';
      inputs[f.key] = n;
    });
    setErrors(bad); setApiError('');
    if (Object.keys(bad).length) return;
    setBusy(true);
    try { navigate('/result', { state: await predict(inputs) }); }
    catch (err) { setApiError(errorText(err)); setBusy(false); }
  };

  return (
    <form className="card medium" onSubmit={submit} noValidate>
      <h2>Enter your health values</h2>
      {FIELDS.map((f) => (
        <label key={f.key}>{f.label}
          <input type="number" step={f.step || 'any'} placeholder={f.ph} value={values[f.key] ?? ''}
            aria-invalid={!!errors[f.key]} onChange={(e) => setValues({ ...values, [f.key]: e.target.value })} />
          <small>{f.help}</small>
          {errors[f.key] && <span className="error">{errors[f.key]}</span>}
        </label>
      ))}
      {apiError && <p className="error" role="alert">{apiError}</p>}
      <button className="btn" disabled={busy}>{busy ? 'Predicting…' : 'Predict'}</button>
      <p className="note">{DISCLAIMER}</p>
    </form>
  );
}
