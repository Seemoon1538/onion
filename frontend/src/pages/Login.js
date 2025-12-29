import React, { useState } from 'react';
import api from '../api/api';

const Login = ({ onLogin }) => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await api.post('/auth/login', { username, password });
    
      const userResponse = await api.get('/users/me');  
      onLogin(response.data.access_token, userResponse.data.role);
    } catch (error) {
      alert('Ошибка логина');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={username} onChange={e => setUsername(e.target.value)} placeholder="Username" />
      <input type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="Password" />
      <button type="submit">Войти</button>
    </form>
  );
};

export default Login;