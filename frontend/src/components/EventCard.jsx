

import { useState } from 'react'
import { CalendarDays, MapPin, Ticket } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import api from '../services/api'

function EventCard({ event }) {
  const { user } = useAuth()

  const [tickets, setTickets] = useState(1)
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  const eventDate = new Date(event.event_date)
  const isPast = eventDate.getTime() <= Date.now()
  const isSoldOut = event.available_seats <= 0

  const date = eventDate.toLocaleDateString('en-IN', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
  })

  const time = eventDate.toLocaleTimeString('en-IN', {
    hour: '2-digit',
    minute: '2-digit',
  })

  const totalPrice = Number(event.ticket_price) * tickets

  const handleBooking = async () => {
    if (!user) {
      setError('Please login to book tickets.')
      return
    }

    if (tickets < 1 || tickets > event.available_seats) {
      setError('Please select a valid ticket quantity.')
      return
    }

    setLoading(true)
    setError('')
    setMessage('')

    try {
      await api.post(`/events/${event.id}/book`, {
        tickets: Number(tickets),
      })

      setMessage('Tickets booked successfully!')
      setTickets(1)

      // Refresh the event list to show updated seats.
      window.location.reload()
    } catch (err) {
      setError(
        err.response?.data?.detail || 'Booking failed. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <article className="overflow-hidden rounded-2xl border border-white/10 bg-slate-900 transition hover:-translate-y-1 hover:border-indigo-500/60">

      <div className="flex h-36 items-center justify-center bg-gradient-to-br from-indigo-900 via-purple-900 to-slate-900">
        <Ticket size={55} className="text-indigo-300" />
      </div>

      <div className="space-y-4 p-5">

        <div className="flex items-center justify-between gap-2">
          <span className="rounded-full bg-indigo-500/15 px-3 py-1 text-xs font-semibold capitalize text-indigo-300">
            {event.category}
          </span>

          <span className="text-xs text-slate-400">
            {event.event_code}
          </span>
        </div>

        <h3 className="text-xl font-bold text-white">
          {event.name}
        </h3>

        <div className="space-y-2 text-sm text-slate-400">
          <p className="flex items-center gap-2">
            <MapPin size={16} className="text-indigo-400" />
            {event.venue}
          </p>

          <p className="flex items-center gap-2">
            <CalendarDays size={16} className="text-indigo-400" />
            {date} at {time}
          </p>
        </div>

        <div className="flex items-center justify-between border-t border-white/10 pt-4">
          <div>
            <p className="text-xs text-slate-400">Ticket price</p>
            <p className="text-xl font-bold text-white">
              ₹{Number(event.ticket_price).toLocaleString('en-IN')}
            </p>
          </div>

          <div className="text-right">
            <p className="text-xs text-slate-400">Available seats</p>
            <p className="font-semibold text-emerald-400">
              {event.available_seats}
            </p>
          </div>
        </div>

        {!isPast && !isSoldOut && (
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Number of tickets
            </label>

            <input
              type="number"
              min="1"
              max={event.available_seats}
              value={tickets}
              onChange={(e) => {
                const value = Number(e.target.value)
                setTickets(value)
                setError('')
              }}
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-3 py-2 text-white outline-none focus:border-indigo-500"
            />

            <p className="mt-2 text-sm text-slate-400">
              Total: ₹{totalPrice.toLocaleString('en-IN')}
            </p>
          </div>
        )}

        {message && (
          <p className="text-sm text-emerald-400">{message}</p>
        )}

        {error && (
          <p className="text-sm text-red-400">{error}</p>
        )}

        <button
          onClick={handleBooking}
          disabled={isPast || isSoldOut || loading}
          className="w-full rounded-lg bg-indigo-600 py-3 font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:bg-slate-700 disabled:text-slate-400"
        >
          {isPast
            ? 'Event Started'
            : isSoldOut
              ? 'Sold Out'
              : loading
                ? 'Booking...'
                : 'Book Tickets'}
        </button>

      </div>
    </article>
  )
}

export default EventCard
