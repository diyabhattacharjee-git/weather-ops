import axios from "axios";

// In Docker/production, Nginx proxies /api requests to the backend,
// so we call relative paths — no need for a full URL.
// Locally (npm run dev), we still fall back to the .env value.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export async function fetchWeather(city) {
  try {
    const response = await apiClient.get("/api/weather", {
      params: { city },
    });
    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.error || "Something went wrong");
    } else if (error.request) {
      throw new Error("Cannot reach the server. Is the backend running?");
    } else {
      throw new Error("Unexpected error occurred");
    }
  }
}

export default apiClient;