/**
 * API Configuration for TerraRex Energy Solar Platform
 * 
 * This file contains the base URL configuration for API calls
 */

// Determine the API base URL from environment variables
// For local development: http://localhost:8000
// For production: https://terrarexenergy-production.up.railway.app
export const API_BASE_URL = import.meta.env.VITE_API_URL || 
  (import.meta.env.DEV 
    ? "http://localhost:8000" 
    : "https://terrarexenergy-production.up.railway.app");

/**
 * API Endpoints
 */
export const API_ENDPOINTS = {
  // Authentication
  AUTH: {
    REGISTER_USER: "/api/auth/register/user/",
    REGISTER_VENDOR: "/api/auth/register/vendor/",
    LOGIN: "/api/auth/login/",
    LOGOUT: "/api/auth/logout/",
  },
  
  // Solar Users
  SOLAR_USERS: {
    LIST: "/api/solar-users/",
    DETAIL: (id: number) => `/api/solar-users/${id}/`,
    ME: "/api/solar-users/me/",
  },
  
  // Vendors
  VENDORS: {
    LIST: "/api/vendors/",
    DETAIL: (id: number) => `/api/vendors/${id}/`,
  },
  
  // Leads
  LEADS: {
    LIST: "/api/leads/",
    DETAIL: (id: number) => `/api/leads/${id}/`,
  },
  
  // Quotations
  QUOTATIONS: {
    LIST: "/api/quotations/",
    DETAIL: (id: number) => `/api/quotations/${id}/`,
  },
  
  // Utilities
  UTILITIES: {
    CHOICES: "/api/choices/",
    DASHBOARD_STATS: "/api/dashboard-stats/",
  },
};

/**
 * Helper function to get authorization header
 */
export const getAuthHeaders = (): Record<string, string> => {
  const token = localStorage.getItem("access_token");
  return {
    "Content-Type": "application/json",
    ...(token && { Authorization: `Bearer ${token}` }),
  };
};

/**
 * Helper function for API calls with error handling
 */
export const apiCall = async (
  url: string,
  method: string = "GET",
  body?: any
): Promise<any> => {
  try {
    const response = await fetch(`${API_BASE_URL}${url}`, {
      method,
      headers: getAuthHeaders(),
      ...(body && { body: JSON.stringify(body) }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || data.error || "Request failed");
    }

    return data;
  } catch (error) {
    console.error("API call failed:", error);
    throw error;
  }
};
