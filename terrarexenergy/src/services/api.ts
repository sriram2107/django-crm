// import axios from 'axios';

// // Get API URL from environment
// const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// // Create axios instance
// const api = axios.create({
//   baseURL: API_URL,
//   headers: {
//     'Content-Type': 'application/json',
//   },
// });

// // ========== CONSUMER REGISTRATION ==========
// export const registerConsumer = async (formData: any) => {
//   try {
//     const response = await api.post('/api/auth/register/user/', formData);
//     return response.data;
//   } catch (error: any) {
//     throw error.response?.data || error.message;
//   }
// };

// // ========== VENDOR REGISTRATION ==========
// export const registerVendor = async (formData: any) => {
//   try {
//     const response = await api.post('/api/auth/register/vendor/', formData);
//     return response.data;
//   } catch (error: any) {
//     throw error.response?.data || error.message;
//   }
// };

// // ========== LOGIN ==========
// export const login = async (username: string, password: string) => {
//   try {
//     const response = await api.post('/api/auth/login/', { username, password });
//     return response.data;
//   } catch (error: any) {
//     throw error.response?.data || error.message;
//   }
// };

// export default api;