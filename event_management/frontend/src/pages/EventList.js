import React, { useEffect, useState } from 'react';
import { fetchEvents } from '../api';
import { Link } from 'react-router-dom';

export default function EventList() {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  async function load() {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchEvents();
      setEvents(data || []);
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    load();
  }, []);

  if (loading) return <div>Loading events…</div>;
  if (error) return <div className="error">Error loading events: {error.message || JSON.stringify(error)}</div>;

  return (
    <div>
      <h1>Upcoming Events</h1>
      <div style={{ marginBottom: 12 }}>
        <button onClick={load}>Refresh</button>
      </div>

      {events.length === 0 && <div className="small">No upcoming events.</div>}

      <ul className="event-list">
        {events.map((ev) => (
          <li key={ev.id} className="event-card">
            <div>
              <Link to={`/events/${ev.id}`}><strong>{ev.title}</strong></Link>
              <div className="meta">{new Date(ev.start_time).toLocaleString()} — ${ev.price_cents / 100}</div>
              <div className="small">Seats available: {ev.seats_available}</div>
            </div>
            <div>
              <Link to={`/events/${ev.id}`}>
                <button>View & Book</button>
              </Link>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
