// src/components/History.jsx
import React, { useState } from 'react';

const History = () => {
  const [history] = useState([
    { id: 1, name: 'Resume_JohnDoe.pdf', date: '2025-07-25' },
    { id: 2, name: 'Resume_JaneSmith.pdf', date: '2025-07-20' },
    { id: 3, name: 'Resume_BobBrown.pdf', date: '2025-07-15' },
  ]);

  return (
    <div>
      <h2>Analysis History</h2>
      {history.length === 0 ? (
        <p>No analysis history found.</p>
      ) : (
        <ul>
          {history.map((item) => (
            <li key={item.id}>
              {item.name} — <em>{item.date}</em>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default History;
