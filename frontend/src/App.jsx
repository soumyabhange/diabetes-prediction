import { Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import ProtectedRoute from './components/ProtectedRoute';
import Welcome from './pages/Welcome';
import Login from './pages/Login';
import Signup from './pages/Signup';
import Prediction from './pages/Prediction';
import Result from './pages/Result';
import Dashboard from './pages/Dashboard';

const guard = (page) => <ProtectedRoute>{page}</ProtectedRoute>;

export default function App() {
  return (<>
    <Navbar />
    <main>
      <Routes>
        <Route path="/" element={<Welcome />} />
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/predict" element={guard(<Prediction />)} />
        <Route path="/result" element={guard(<Result />)} />
        <Route path="/dashboard" element={guard(<Dashboard />)} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </main>
    <Footer />
  </>);
}
