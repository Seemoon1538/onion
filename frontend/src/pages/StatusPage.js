import React, { useEffect, useState } from 'react';
import api from '../api/api';

const StatusPage = () => {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    const fetchHistory = async () => {
      try {
        const response = await api.get('/reports/history');
        setHistory(response.data);
      } catch (error) {
        console.error(error);
      }
    };
    fetchHistory();
  }, []);

  return (
    <div>
      <h2>История отчётов</h2>
      <ul>
        {history.map((item, index) => (
          <li key={index}>{item.timestamp}: {item.text}</li>
        ))}
      </ul>
      {/* Кнопки экспорта */}
      {history.map((item) => (
        <div key={item.id}>
          <a href={`/reports/export/${item.id}/text`}>Текст</a>
          <a href={`/reports/export/${item.id}/pdf`}>PDF</a>
        </div>
      ))}
    </div>
  );
};

export default StatusPage;