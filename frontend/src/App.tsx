import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Dashboard from './pages/Dashboard';
import About from './pages/About';

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-base">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/about" element={<About />} />
        </Routes>
        <footer className="border-t border-base-border mt-20 py-8 text-center text-text-muted text-xs">
          Dept. of AI & Data Science · AGI1401 — AI & Advanced Programming · Batch 2023-2027
        </footer>
      </div>
    </BrowserRouter>
  );
}
