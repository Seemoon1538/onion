import React, { useState } from 'react';
import api from '../api/api';

const CouriersPage = ({ role }) => {
  const [productId, setProductId] = useState('');
  const [quantity, setQuantity] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/reports/courier', { product_id: parseInt(productId), quantity_issued: parseFloat(quantity) });
      alert('Отчёт создан');
    } catch (error) {
      alert('Ошибка');
    }
  };

  if (role === 'courier') {
  
    return <div>Ваш отчёт: [Fetch history]</div>;  
  }

  return (
    <form onSubmit={handleSubmit}>
      <input value={productId} onChange={e => setProductId(e.target.value)} placeholder="Product ID" />
      <input value={quantity} onChange={e => setQuantity(e.target.value)} placeholder="Quantity Issued" />
      <button type="submit">Добавить</button>
    </form>
  );
};

export default CouriersPage;