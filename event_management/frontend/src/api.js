import axios from 'axios';


const API = axios.create({ baseURL: process.env.REACT_APP_API_BASE || '/api' });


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