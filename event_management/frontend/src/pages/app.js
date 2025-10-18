import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_BASE || '/api';

const API = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
    Accept: 'application/json',
  },
});

// Optional: add response interceptor for nicer error objects
API.interceptors.response.use(
  (res) => res,
  (err) => {
    // normalize error
    if (err.response) {
      const payload = err.response.data || { message: err.response.statusText };
      return Promise.reject(payload);
    }
    return Promise.reject({ message: err.message || 'Network error' });
  }
);

export async function fetchEvents() {
  const res = await API.get('/events/');
  return res.data;
}

export async function fetchEvent(id) {
  const res = await API.get(`/events/${id}/`);
  return res.data;
}

export async function createBooking(payload) {
  const res = await API.post('/bookings/', payload);
  return res.data;
}
