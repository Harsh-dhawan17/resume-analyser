import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';
import ErrorBoundary from './ErrorBoundary'; // ✅ import the new ErrorBoundary

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <ErrorBoundary> {/* ✅ Wrap App inside ErrorBoundary */}
      <App />
    </ErrorBoundary>
  </React.StrictMode>
);

// Optional: Performance logging
reportWebVitals();
