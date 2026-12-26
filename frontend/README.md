# DiabCare AI (frontend)
Educational college prototype, not a medical diagnosis tool.

## Run locally
1. Install Node.js 20 or newer.
2. `cd frontend`, then `npm install`.
3. Copy `.env.example` to `.env`.
4. `npm run dev`, then open http://localhost:5173.
Without the Flask backend, pages load but sign up, login, prediction and history show an error.

## API contract (agree on this with Member 3)
| Endpoint | Request | Success response |
|---|---|---|
| POST /api/auth/signup | {name, identifier, password} | {message} |
| POST /api/auth/login | {identifier, password} | {token, user:{name}} |
| POST /api/predict (token) | {pregnancies, glucose, blood_pressure, bmi, age} | {prediction: 0 or 1, probability: 0 to 1} |
| GET /api/history (token) | | {history:[{id, created_at (UTC), prediction, probability, pregnancies, glucose, blood_pressure, bmi, age}]}, newest first |

The token arrives as `Authorization: Bearer <token>`. Errors: `{"error": "message"}` with status 400/401/409/500.

## Backend checklist
- `CORS(app, origins=["http://localhost:5173", "https://YOUR-APP.vercel.app"])`
- Hash passwords (`werkzeug.security`), expire tokens, validate inputs again.
- `/api/predict` saves each result for the logged-in user.
- Feed the model in this order: Pregnancies, Glucose, BloodPressure, BMI, Age.

## Note for Member 1
In the Pima data, 0 in Glucose, BloodPressure or BMI means "missing". Impute these inside the saved pipeline. BloodPressure is diastolic; Glucose is the 2-hour test value. Everyone in the data is 21 or older.

## Deploy
**Render (backend):** new Web Service from the repo; build `pip install -r requirements.txt` (include gunicorn); start `gunicorn app:app`; put the secret key in environment variables. SQLite files are erased on redeploy or restart unless you attach a persistent disk (paid), so free-tier history is temporary.

**Vercel (frontend):** import the repo, set Root Directory to `frontend`, add `VITE_API_URL` = your Render URL (no trailing slash), deploy.
