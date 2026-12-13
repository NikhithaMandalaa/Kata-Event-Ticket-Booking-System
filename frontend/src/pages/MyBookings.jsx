

import { useEffect, useState } from 'react'
import api from '../services/api'
import Navbar from '../components/Navbar'

function MyBookings() {
  const [bookings, setBookings] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const fetchBookings = async () => {
    try {
      const response = await api.get('/bookings/me')
      setBookings(response.data)
      setError('')
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to load bookings.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchBookings()
  }, [])

  const cancelBooking = async (bookingId) => {
    if (!window.confirm('Are you sure you want to cancel this booking?')) {
      return
    }

    try {
      await api.post(`/bookings/${bookingId}/cancel`)
      alert('Booking cancelled successfully!')
      await fetchBookings()
    } catch (err) {
      alert(err.response?.data?.detail || 'Unable to cancel booking.')
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <Navbar />

      <main className="mx-auto max-w-6xl px-6 py-10">
        <h1 className="mb-2 text-3xl font-bold">My Bookings</h1>
        <p className="mb-8 text-slate-400">
          View and manage your event bookings.
        </p>

        {loading ? (
          <p>Loading bookings...</p>
        ) : error ? (
          <p className="text-red-400">{error}</p>
        ) : bookings.length === 0 ? (
          <p className="rounded-xl bg-slate-900 p-6 text-slate-300">
            You haven't booked any events yet.
          </p>
        ) : (
          <div className="grid gap-5 md:grid-cols-2">
            {bookings.map((booking) => (
              <div
                key={booking.id}
                className="rounded-xl border border-slate-800 bg-slate-900 p-6"
              >
                <h2 className="text-xl font-semibold">
                  Booking #{booking.id}
                </h2>

                <p className="mt-3 text-slate-400">
                  Event ID: {booking.event_id}
                </p>

                <p className="text-slate-400">
                  Tickets: {booking.tickets}
                </p>

                <p className="text-slate-400">
                  Total Price: ₹{booking.total_price}
                </p>

                <p className="text-slate-400">
                  Status: {booking.status}
                </p>

                <p className="mt-2 text-sm text-slate-500">
                  Booked at: {new Date(booking.booked_at).toLocaleString()}
                </p>

                {booking.status?.toLowerCase() === 'confirmed' && (
                  <button
                    onClick={() => cancelBooking(booking.id)}
                    className="mt-5 rounded-lg bg-red-600 px-4 py-2 font-medium hover:bg-red-700"
                  >
                    Cancel Booking
                  </button>
                )}
              </div>
            ))}
          </div>
        )}
      </main>
    </div>
  )
}

export default MyBookings
