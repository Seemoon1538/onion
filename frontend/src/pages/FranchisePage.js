import React, { useState } from 'react';
import api from '../api/api';

const FranchisePage = ({ role }) => {
  const [productId, setProductId] = useState('');
  const [quantity, setQuantity] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/reports/franchise', { product_id: parseInt(productId), quantity_sold: parseFloat(quantity) });
      alert('Отчёт создан');
    } catch (error) {
      alert('Ошибка');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={productId} onChange={e => setProductId(e.target.value)} placeholder="Product ID" />
      <input value={quantity} onChange={e => setQuantity(e.target.value)} placeholder="Quantity Sold" />
      <button type="submit">Добавить</button>
    </form>
  );
};

export default FranchisePage;