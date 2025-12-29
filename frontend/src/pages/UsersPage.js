import React, { useState } from 'react';
import api from '../api/api';

const UsersPage = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState('courier');

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/users/create', { username, password, role });
      alert('Пользователь создан');
    } catch (error) {
      alert('Ошибка');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={username} onChange={e => setUsername(e.target.value)} placeholder="Username" />
      <input type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="Password" />
      <select value={role} onChange={e => setRole(e.target.value)}>
        <option value="admin">Admin</option>
        <option value="franchise">Franchise</option>
        <option value="courier">Courier</option>
      </select>
      <button type="submit">Создать</button>
    </form>
  );
};

export default UsersPage;