import React, { useEffect, useState } from 'react';
import { fetchEvent } from '../api';
import BookingForm from '../components/BookingForm';
import { useParams, useNavigate } from 'react-router-dom';

export default function EventDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [event, setEvent] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  async function load() {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchEvent(id);
      setEvent(data);
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  if (loading) return <div>Loading event…</div>;
  if (error) return <div className="error">Error: {error.message || JSON.stringify(error)}</div>;
  if (!event) return <div className="small">Event not found.</div>;

  return (
    <div>
      <div className="event-details">
        <h1>{event.title}</h1>
        <div className="meta">
          {new Date(event.start_time).toLocaleString()} — {new Date(event.end_time).toLocaleString()}
        </div>
        <p>{event.description}</p>
        <p><strong>Venue:</strong> {event.venue || '—'}</p>
        <p className="small">Seats available: {event.seats_available}</p>
      </div>

      <BookingForm
        event={event}
        onSuccess={(booking) => {
          // optionally reload event to refresh seats_available
          load();
          // show a confirmation and return to list after short delay
          setTimeout(() => navigate('/'), 1200);
        }}
      />
    </div>
  );
}
