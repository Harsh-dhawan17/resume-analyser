import React from 'react';
import { Routes, Route, Link, useLocation } from 'react-router-dom';
import UploadResume from './UploadResume';
import History from './History';
import Settings from './Settings';

const Dashboard = () => {
  const location = useLocation();

  const navLinks = [
    { name: 'Home', path: '/dashboard' },
    { name: 'Upload Resume', path: '/dashboard/upload' },
    { name: 'Analysis History', path: '/dashboard/history' },
    { name: 'Settings', path: '/dashboard/settings' },
  ];

  return (
    <div style={{ display: 'flex', minHeight: '100vh', backgroundColor: '#f4f4f4' }}>
      <aside style={{ width: '250px', backgroundColor: '#1e293b', color: 'white', padding: '20px' }}>
        <h2 style={{ marginBottom: '30px', fontSize: '24px' }}>Dashboard</h2>
        <nav>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            {navLinks.map((link, index) => (
              <li key={index} style={{ marginBottom: '20px' }}>
                <Link
                  to={link.path}
                  style={{
                    color: location.pathname === link.path ? '#38bdf8' : 'white',
                    textDecoration: 'none',
                    fontWeight: location.pathname === link.path ? 'bold' : 'normal',
                  }}
                >
                  {link.name}
                </Link>
              </li>
            ))}
          </ul>
        </nav>
      </aside>

      <main style={{ flex: 1, padding: '40px' }}>
        <Routes>
          <Route path="/" element={<h1>Welcome to the Dashboard</h1>} />
          <Route path="/upload" element={<UploadResume />} />
          <Route path="/history" element={<History />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </main>
    </div>
  );
};

export default Dashboard;
