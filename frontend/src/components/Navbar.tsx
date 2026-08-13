import { Link, useLocation } from 'react-router-dom';
import { ShieldAlert } from 'lucide-react';

export default function Navbar() {
  const { pathname } = useLocation();
  const links = [
    { to: '/', label: 'Home' },
    { to: '/dashboard', label: 'Dashboard' },
    { to: '/about', label: 'About' },
  ];

  return (
    <nav className="border-b border-base-border bg-base/80 backdrop-blur-md sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-2.5 group">
          <div className="w-8 h-8 bg-accent rounded-lg flex items-center justify-center">
            <ShieldAlert className="w-5 h-5 text-white" />
          </div>
          <span className="font-display font-bold text-lg">DisasterGuard <span className="text-accent">AI</span></span>
        </Link>
        <div className="flex items-center gap-6">
          {links.map(l => (
            <Link key={l.to} to={l.to} className={`nav-link ${pathname === l.to ? 'active' : ''}`}>
              {l.label}
            </Link>
          ))}
        </div>
      </div>
    </nav>
  );
}
