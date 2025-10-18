import React from 'react';
import { Routes, Route, Link } from 'react-router-dom';
import EventList from './pages/EventList';
import EventDetail from './pages/EventDetail';

export default function App() {
  return (
    <div className="app">
      <header className="header">
        <div className="container">
          <Link to="/" className="brand">Event Booking</Link>
        </div>
      </header>

      <main className="container">
        <Routes>
          <Route path="/" element={<EventList />} />
          <Route path="/events/:id" element={<EventDetail />} />
        </Routes>
      </main>

      <footer className="footer">
        <div className="container">© {new Date().getFullYear()} Event Booking</div>
      </footer>
    </div>
  );
}
