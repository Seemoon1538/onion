import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import Login from './pages/Login';
import UsersPage from './pages/UsersPage';
import CouriersPage from './pages/CouriersPage';
import FranchisePage from './pages/FranchisePage';
import StatusPage from './pages/StatusPage';

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [role, setRole] = useState(localStorage.getItem('role'));

  const handleLogin = (newToken, newRole) => {
    setToken(newToken);
    setRole(newRole);
    localStorage.setItem('token', newToken);
    localStorage.setItem('role', newRole);
  };

  const handleLogout = () => {
    setToken(null);
    setRole(null);
    localStorage.removeItem('token');
    localStorage.removeItem('role');
  };

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <Router>
      <Sidebar role={role} onLogout={handleLogout} />
      <div className="content">
        <Routes>
          <Route path="/users/add" element={role === 'admin' ? <UsersPage /> : <Navigate to="/" />} />
          <Route path="/couriers" element={<CouriersPage role={role} />} />
          <Route path="/franchise" element={<FranchisePage role={role} />} />
          <Route path="/status" element={<StatusPage />} />
          <Route path="*" element={<Navigate to="/status" />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;