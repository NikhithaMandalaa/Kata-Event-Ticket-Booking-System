
import { useEffect, useState } from 'react'
import { Search, CalendarDays } from 'lucide-react'
import Navbar from '../components/Navbar'
import EventCard from '../components/EventCard'
import api from '../services/api'

function Home() {
  const [events, setEvents] = useState([])
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('all')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const response = await api.get('/events')
        setEvents(response.data)
      } catch (err) {
        console.error('Error fetching events:', err)
        setError('Unable to load events. Please try again.')
      } finally {
        setLoading(false)
      }
    }

    fetchEvents()
  }, [])

  const categories = [
    'all',
    'concert',
    'conference',
    'sports',
    'theatre',
  ]

  const filteredEvents = events.filter((event) => {
    const matchesSearch =
      event.name.toLowerCase().includes(search.toLowerCase()) ||
      event.venue.toLowerCase().includes(search.toLowerCase())

    const matchesCategory =
      category === 'all' ||
      event.category.toLowerCase() === category

    return matchesSearch && matchesCategory
  })

  return (
    <div className="min-h-screen bg-slate-950 text-white">

      <Navbar />

      <main className="mx-auto max-w-7xl px-6 py-12">

        <section className="rounded-3xl bg-gradient-to-r from-indigo-950 via-purple-950 to-slate-900 px-8 py-16 md:px-14">

          <p className="mb-4 font-semibold uppercase tracking-widest text-indigo-300">
            Discover unforgettable experiences
          </p>

          <h1 className="max-w-3xl text-4xl font-extrabold leading-tight md:text-6xl">
            Find Your Next
            <span className="text-indigo-400"> Great Experience.</span>
          </h1>

          <p className="mt-5 max-w-xl text-slate-300">
            Discover amazing events, book your tickets and make
            memories that last forever.
          </p>

          <div className="mt-8 flex max-w-2xl items-center gap-3 rounded-xl border border-white/10 bg-slate-900 p-3">

            <Search className="text-indigo-400" />

            <input
              type="text"
              placeholder="Search events or venues..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full bg-transparent text-white outline-none placeholder:text-slate-500"
            />

          </div>

        </section>

        <section className="mt-14">

          <div className="mb-7 flex flex-wrap items-center justify-between gap-4">

            <div>
              <p className="mb-2 flex items-center gap-2 text-sm font-semibold text-indigo-400">
                <CalendarDays size={17} />
                WHAT'S HAPPENING
              </p>

              <h2 className="text-3xl font-bold">
                Explore Events
              </h2>
            </div>

            <span className="text-sm text-slate-400">
              {filteredEvents.length} events found
            </span>

          </div>

          <div className="mb-8 flex flex-wrap gap-3">

            {categories.map((item) => (
              <button
                key={item}
                onClick={() => setCategory(item)}
                className={`rounded-full px-5 py-2 text-sm font-medium capitalize transition ${
                  category === item
                    ? 'bg-indigo-600 text-white'
                    : 'border border-white/10 bg-slate-900 text-slate-300 hover:border-indigo-500'
                }`}
              >
                {item}
              </button>
            ))}

          </div>

          {loading && (
            <p className="py-16 text-center text-slate-400">
              Loading events...
            </p>
          )}

          {error && (
            <p className="py-10 text-center text-red-400">
              {error}
            </p>
          )}

          {!loading && !error && filteredEvents.length === 0 && (
            <div className="rounded-2xl border border-dashed border-white/20 bg-slate-900/50 px-6 py-16 text-center">

              <CalendarDays
                size={48}
                className="mx-auto mb-5 text-indigo-400"
              />

              <h3 className="text-xl font-bold">
                {events.length === 0
                  ? 'No events available yet'
                  : 'No matching events found'}
              </h3>

              <p className="mt-3 text-slate-400">
                {events.length === 0
                  ? 'New events will appear here once they are added.'
                  : 'Try another search term or category.'}
              </p>

            </div>
          )}

          {!loading && !error && filteredEvents.length > 0 && (
            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {filteredEvents.map((event) => (
                <EventCard key={event.id} event={event} />
              ))}
            </div>
          )}

        </section>

      </main>

      <footer className="border-t border-white/10 py-6 text-center text-sm text-slate-500">
        © 2026 EventSphere. All rights reserved.
      </footer>

    </div>
  )
}

export default Home
