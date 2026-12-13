import { Ticket, LogIn, LogOut, Shield } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav className="sticky top-0 z-50 border-b border-white/10 bg-slate-950/95 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">

        <a href="/" className="flex items-center gap-2">
          <div className="rounded-xl bg-indigo-600 p-2">
            <Ticket size={23} className="text-white" />
          </div>

          <span className="text-xl font-bold text-white">
            Event<span className="text-indigo-400">Sphere</span>
          </span>
        </a>

        <div className="hidden items-center gap-8 md:flex">
          <a href="/" className="text-sm text-indigo-400">
            Explore Events
          </a>

          {user && (
            <a href="/my-bookings" className="text-sm text-slate-300 hover:text-white">
              My Bookings
            </a>
          )}

          {user?.role === 'admin' && (
            <a href="/admin" className="flex items-center gap-2 text-sm text-slate-300 hover:text-white">
              <Shield size={17} />
              Admin
            </a>
          )}
        </div>

        {user ? (
          <button
            onClick={handleLogout}
            className="flex items-center gap-2 rounded-lg bg-red-600 px-4 py-2 text-sm font-semibold text-white hover:bg-red-700"
          >
            <LogOut size={17} />
            Logout
          </button>
        ) : (
          <a
            href="/login"
            className="flex items-center gap-2 rounded-lg bg-indigo-600 px-4 py-2 text-sm font-semibold text-white hover:bg-indigo-700"
          >
            <LogIn size={17} />
            Login
          </a>
        )}

      </div>
    </nav>
  )
}

export default Navbar