import { Link, NavLink, useNavigate, useLocation } from 'react-router-dom';
import { HeartPulse } from 'lucide-react';
import { getSession, logout } from '../services/api';

export default function Navbar() {
  const navigate = useNavigate();
  useLocation(); // re-render on page change so the links stay current
  return (
    <header className="nav">
      <Link to="/" className="logo"><HeartPulse /> DiabCare AI</Link>
      <nav>
        {getSession() ? (<>
          <NavLink to="/predict">Predict</NavLink>
          <NavLink to="/dashboard">Dashboard</NavLink>
          <button className="btn ghost" onClick={() => { logout(); navigate('/'); }}>Log out</button>
        </>) : (<>
          <NavLink to="/login">Login</NavLink>
          <Link to="/signup" className="btn">Sign up</Link>
        </>)}
      </nav>
    </header>
  );
}
