
import { useEffect, useState } from 'react'
import api from '../services/api'

function AdminDashboard() {
  const [events, setEvents] = useState([])
  const [loading, setLoading] = useState(true)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [editingId, setEditingId] = useState(null)

  const emptyForm = {
    event_code: '',
    name: '',
    venue: '',
    category: '',
    event_date: '',
    ticket_price: '',
    total_seats: '',
  }

  const [form, setForm] = useState(emptyForm)
  const [seatInputs, setSeatInputs] = useState({})

  const loadEvents = async () => {
    try {
      const response = await api.get('/events')
      setEvents(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to load events.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadEvents()
  }, [])

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  const resetForm = () => {
    setForm(emptyForm)
    setEditingId(null)
  }

  const handleSubmit = async (e) => {

    e.preventDefault()
    setMessage('')
    setError('')

    const payload = {
      ...form,
      event_date: new Date(form.event_date).toISOString(),
      ticket_price: Number(form.ticket_price),
      total_seats: Number(form.total_seats),
    }

    try {
      if (editingId) {
        await api.put(`/events/${editingId}`, payload)
        setMessage('Event updated successfully!')
      } else {
        await api.post('/events', payload)
        setMessage('Event created successfully!')
      }

      resetForm()
      await loadEvents()
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to save event.')
    }
  }

  const handleEdit = (event) => {
    setEditingId(event.id)
    setForm({
      event_code: event.event_code,
      name: event.name,
      venue: event.venue,
      category: event.category,
      event_date: event.event_date.slice(0, 16),
      ticket_price: event.ticket_price,
      total_seats: event.total_seats,
    })
    setMessage('')
    setError('')
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const handleDelete = async (eventId) => {
    if (!window.confirm('Are you sure you want to delete this event?')) return

    setMessage('')
    setError('')

    try {
      await api.delete(`/events/${eventId}`)
      setMessage('Event deleted successfully!')
      await loadEvents()
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to delete event.')
    }
  }

  const handleAddSeats = async (eventId) => {
    const seats = Number(seatInputs[eventId])

    if (!Number.isInteger(seats) || seats <= 0) {
      setError('Enter a valid positive number of seats.')
      return
    }

    setMessage('')
    setError('')

    try {
      await api.post(`/events/${eventId}/add-seats`, { seats })
      setMessage('Seats added successfully!')
      setSeatInputs({ ...seatInputs, [eventId]: '' })
      await loadEvents()
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to add seats.')
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 px-4 py-10 text-white sm:px-8">
      <div className="mx-auto max-w-7xl">
        <div className="mb-8 flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm font-semibold uppercase tracking-widest text-cyan-400">
              Administration
            </p>
            <h1 className="mt-2 text-3xl font-bold">Admin Dashboard</h1>
            <p className="mt-2 text-slate-400">
              Create and manage your events.
            </p>
          </div>

          <a href="/" className="rounded-lg bg-slate-800 px-4 py-2 hover:bg-slate-700">
            Back to Events
          </a>
        </div>

        {message && (
          <div className="mb-5 rounded-lg bg-green-900/40 p-3 text-green-300">
            {message}
          </div>
        )}

        {error && (
          <div className="mb-5 rounded-lg bg-red-900/40 p-3 text-red-300">
            {error}
          </div>
        )}

        <section className="mb-10 rounded-2xl border border-slate-700 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">
            {editingId ? 'Update Event' : 'Create New Event'}
          </h2>

          <form onSubmit={handleSubmit} className="grid gap-4 sm:grid-cols-2">
            {[
              ['event_code', 'Event Code', 'text'],
              ['name', 'Event Name', 'text'],
              ['venue', 'Venue', 'text'],
              ['category', 'Category', 'text'],
              ['event_date', 'Event Date and Time', 'datetime-local'],
              ['ticket_price', 'Ticket Price', 'number'],
              ['total_seats', 'Total Seats', 'number'],
            ].map(([name, label, type]) => (
              <label key={name} className="text-sm text-slate-300">
                {label}
                <input
                  required
                  type={type}
                  name={name}
                  value={form[name]}
                  onChange={handleChange}
                  min={type === 'number' ? '0' : undefined}
                  step={name === 'ticket_price' ? '0.01' : '1'}
                  className="mt-2 w-full rounded-lg border border-slate-600 bg-slate-800 px-3 py-2 text-white outline-none focus:border-cyan-400"
                />
              </label>
            ))}

            <div className="flex flex-wrap items-end gap-3 sm:col-span-2">
              <button
                type="submit"
                className="rounded-lg bg-cyan-600 px-5 py-2 font-semibold hover:bg-cyan-500"
              >
                {editingId ? 'Update Event' : 'Create Event'}
              </button>

              {editingId && (
                <button
                  type="button"
                  onClick={resetForm}
                  className="rounded-lg bg-slate-700 px-5 py-2 hover:bg-slate-600"
                >
                  Cancel Edit
                </button>
              )}
            </div>
          </form>
        </section>

        <section>
          <h2 className="mb-5 text-xl font-semibold">Manage Events</h2>

          {loading ? (
            <p className="text-slate-400">Loading events...</p>
          ) : events.length === 0 ? (
            <p className="text-slate-400">No events found.</p>
          ) : (
            <div className="grid gap-5 lg:grid-cols-2">
              {events.map((event) => (
                <article
                  key={event.id}
                  className="rounded-2xl border border-slate-700 bg-slate-900 p-5"
                >
                  <div className="flex flex-wrap justify-between gap-3">
                    <div>
                      <h3 className="text-lg font-bold">{event.name}</h3>
                      <p className="mt-1 text-sm text-slate-400">
                        {event.event_code} · {event.category}
                      </p>
                      <p className="mt-2 text-sm text-slate-300">{event.venue}</p>
                    </div>
                    <p className="font-semibold text-cyan-400">
                      ₹{event.ticket_price}
                    </p>
                  </div>

                  <div className="my-4 grid grid-cols-2 gap-3 text-sm">
                    <p className="text-slate-400">
                      Total seats: <strong className="text-white">{event.total_seats}</strong>
                    </p>
                    <p className="text-slate-400">
                      Available: <strong className="text-white">{event.available_seats}</strong>
                    </p>
                  </div>

                  <div className="flex flex-wrap gap-2">
                    <button
                      onClick={() => handleEdit(event)}
                      className="rounded-lg bg-blue-700 px-4 py-2 text-sm hover:bg-blue-600"
                    >
                      Edit
                    </button>

                    <button
                      onClick={() => handleDelete(event.id)}
                      className="rounded-lg bg-red-700 px-4 py-2 text-sm hover:bg-red-600"
                    >
                      Delete
                    </button>
                  </div>

                  <div className="mt-4 flex flex-wrap gap-2">
                    <input
                      type="number"
                      min="1"
                      placeholder="Number of seats"
                      value={seatInputs[event.id] || ''}
                      onChange={(e) =>
                        setSeatInputs({
                          ...seatInputs,
                          [event.id]: e.target.value,
                        })
                      }
                      className="min-w-0 flex-1 rounded-lg border border-slate-600 bg-slate-800 px-3 py-2 text-sm"
                    />
                    <button
                      onClick={() => handleAddSeats(event.id)}
                      className="rounded-lg bg-emerald-700 px-4 py-2 text-sm hover:bg-emerald-600"
                    >
                      Add Seats
                    </button>
                  </div>
                </article>
              ))}
            </div>
          )}
        </section>
      </div>
    </div>
  )
}

export default AdminDashboard
