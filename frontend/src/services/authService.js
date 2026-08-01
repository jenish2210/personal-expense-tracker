import api from './api';

export const authService = {
  initiateRegister: async (email) => {
    return await api.post('/auth/register', { email });
  },

  verifyRegister: async (email, otp, name) => {
    return await api.post('/auth/register/verify', { email, otp, name });
  },

  initiateLogin: async (email) => {
    return await api.post('/auth/login', { email });
  },

  verifyLogin: async (email, otp) => {
    return await api.post('/auth/login/verify', { email, otp });
  },

  logout: async () => {
    try {
      await api.post('/auth/logout');
    } catch (e) {
      // Ignore network error on logout
    } finally {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
    }
  },

  getUserProfile: async () => {
    return await api.get('/users/me');
  }
};
