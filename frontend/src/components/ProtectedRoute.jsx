import { Navigate } from 'react-router-dom';
import { getSession } from '../services/api';
// The backend must ALSO check the token; this only guards the screen
export default function ProtectedRoute({ children }) {
  return getSession() ? children : <Navigate to="/login" replace />;
}
