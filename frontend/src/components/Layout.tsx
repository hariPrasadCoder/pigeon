import { Outlet, Link, useLocation } from 'react-router-dom'
import { MessageSquare, CheckSquare, Calendar, LogOut } from 'lucide-react'
import { cn } from '../lib/utils'
import { supabase } from '../lib/supabase'
import { Button } from './ui/button'

export default function Layout() {
  const location = useLocation()

  const handleLogout = async () => {
    await supabase.auth.signOut()
  }

  const navigation = [
    { name: 'AI Chat', href: '/', icon: MessageSquare },
    { name: 'Todos', href: '/todos', icon: CheckSquare },
    { name: 'Calendar', href: '/calendar', icon: Calendar },
  ]

  return (
    <div className="flex h-screen bg-white">
      <aside className="w-64 border-r border-gray-200 flex flex-col">
        <div className="p-6">
          <h1 className="text-2xl font-bold">Pigeon</h1>
          <p className="text-sm text-gray-500">AI Communication Hub</p>
        </div>
        <nav className="flex-1 px-3 space-y-1">
          {navigation.map((item) => {
            const isActive = location.pathname === item.href
            return (
              <Link
                key={item.name}
                to={item.href}
                className={cn(
                  "flex items-center px-3 py-2 rounded-lg text-sm font-medium transition-colors",
                  isActive
                    ? "bg-gray-900 text-white"
                    : "text-gray-700 hover:bg-gray-100"
                )}
              >
                <item.icon className="w-5 h-5 mr-3" />
                {item.name}
              </Link>
            )
          })}
        </nav>
        <div className="p-4 border-t border-gray-200 space-y-2">
          <div>
            <p className="text-sm text-gray-600">User Name</p>
            <p className="text-xs text-gray-400">user@company.com</p>
          </div>
          <Button
            variant="outline"
            size="sm"
            className="w-full"
            onClick={handleLogout}
          >
            <LogOut className="w-4 h-4 mr-2" />
            Logout
          </Button>
        </div>
      </aside>
      <main className="flex-1 flex flex-col overflow-hidden">
        <Outlet />
      </main>
    </div>
  )
}
