import api from './api';
import axios from 'axios';

const API_BASE_URL = (import.meta.env.VITE_API_URL || 'http://localhost:8000') + '/api/v1';

export const expenseService = {
  addExpense: async (formData) => {
    return await api.post('/expenses', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  getExpenses: async (params = {}) => {
    const query = new URLSearchParams();
    if (params.month) query.append('month', params.month);
    if (params.category) query.append('category', params.category);
    if (params.search) query.append('search', params.search);
    if (params.sort_by) query.append('sort_by', params.sort_by);
    if (params.page) query.append('page', params.page);
    if (params.page_size) query.append('page_size', params.page_size);

    return await api.get(`/expenses?${query.toString()}`);
  },

  getExpenseTotal: async (month) => {
    const url = month ? `/expenses/total?month=${encodeURIComponent(month)}` : '/expenses/total';
    return await api.get(url);
  },

  getExpenseById: async (id) => {
    return await api.get(`/expenses/${id}`);
  },

  deleteExpense: async (id) => {
    return await api.delete(`/expenses/${id}`);
  },

  exportCSV: async (month) => {
    const token = localStorage.getItem('token');
    const url = month 
      ? `${API_BASE_URL}/expenses/export/csv?month=${encodeURIComponent(month)}` 
      : `${API_BASE_URL}/expenses/export/csv`;
      
    const response = await axios.get(url, {
      headers: { Authorization: `Bearer ${token}` },
      responseType: 'blob'
    });
    return response.data;
  },

  exportPDF: async (month) => {
    const token = localStorage.getItem('token');
    const url = month 
      ? `${API_BASE_URL}/expenses/export/pdf?month=${encodeURIComponent(month)}` 
      : `${API_BASE_URL}/expenses/export/pdf`;
      
    const response = await axios.get(url, {
      headers: { Authorization: `Bearer ${token}` },
      responseType: 'blob'
    });
    return response.data;
  }
};
