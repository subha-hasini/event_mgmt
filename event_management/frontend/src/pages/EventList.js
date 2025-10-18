import React, { useState, useEffect } from 'react';
import { fetchEvents } from '../api'; // your API helper

export default function EventList() {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let cancelled = false;

    async function load() {
      setLoading(true);
      setError(null);
      try {
        const data = await fetchEvents();
        if (!cancelled) setEvents(data);
      } catch (err) {
        if (!cancelled) setError(err);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    load();

    // cleanup in case the component unmounts before the fetch finishes
    return () => { cancelled = true; };
  }, []); // empty dependency array → run once on mount

  if (loading) return <div>Loading…</div>;
  if (error) return <div>Error: {String(error)}</div>;

  return (
    <div>
      <h1>Upcoming Events</h1>
      <ul>
        {events.map(ev => (
          <li key={ev.id}>
            <strong>{ev.title}</strong> — {new Date(ev.start_time).toLocaleString()}
            <div>Seats available: {ev.seats_available}</div>
          </li>
        ))}
      </ul>
    </div>
  );
}
