import React from 'react';
import { Link } from 'react-router-dom';

const Sidebar = ({ role, onLogout }) => (
  <div className="sidebar">
    <ul>
      {role === 'admin' && <li><Link to="/users/add">Добавление пользователей</Link></li>}
      <li><Link to="/couriers">Курьеры</Link></li>
      <li><Link to="/franchise">Франшиза</Link></li>
      <li><Link to="/status">Статусы</Link></li>
    </ul>
    <button onClick={onLogout}>Выход</button>
  </div>
);

export default Sidebar;