import React, { useState, useEffect } from 'react';
import axios from 'axios';

const Settings = () => {
  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [theme, setTheme] = useState('light');

  // Load saved theme on component mount
  useEffect(() => {
    const savedTheme = localStorage.getItem('theme') || 'light';
    setTheme(savedTheme);
    document.body.className = savedTheme;
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('loggedIn');
    window.location.href = '/';
  };

  const handleChangePassword = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://localhost:8000/change-password", {
        currentPassword,
        newPassword,
      });

      if (res.data.success) {
        alert("Password changed successfully!");
        setCurrentPassword('');
        setNewPassword('');
      } else {
        alert(res.data.message || "Failed to update password.");
      }
    } catch (error) {
      console.error("Error:", error);
      alert("An error occurred while changing the password.");
    }
  };

  const handleThemeChange = () => {
    const newTheme = theme === 'light' ? 'dark' : 'light';
    setTheme(newTheme);
    localStorage.setItem("theme", newTheme);
    document.body.className = newTheme;
  };

  return (
    <div>
      <h2>Settings</h2>

      <div style={styles.section}>
        <h4>Change Password</h4>
        <form onSubmit={handleChangePassword}>
          <input
            type="password"
            placeholder="Current Password"
            value={currentPassword}
            onChange={(e) => setCurrentPassword(e.target.value)}
            required
            style={styles.input}
          />
          <input
            type="password"
            placeholder="New Password"
            value={newPassword}
            onChange={(e) => setNewPassword(e.target.value)}
            required
            style={styles.input}
          />
          <button type="submit" style={styles.button}>Update Password</button>
        </form>
      </div>

      <div style={styles.section}>
        <h4>Preferences</h4>
        <button onClick={handleThemeChange} style={styles.button}>
          Switch to {theme === 'light' ? 'Dark' : 'Light'} Theme
        </button>
      </div>

      <div style={styles.section}>
        <h4>Session</h4>
        <button onClick={handleLogout} style={{ ...styles.button, backgroundColor: '#e74c3c' }}>
          Logout
        </button>
      </div>
    </div>
  );
};

const styles = {
  section: {
    marginTop: 20,
    marginBottom: 30,
  },
  input: {
    display: 'block',
    marginTop: 10,
    marginBottom: 10,
    padding: '10px',
    width: '300px',
    borderRadius: '4px',
    border: '1px solid #ccc',
  },
  button: {
    marginTop: 10,
    padding: '10px 20px',
    backgroundColor: '#3498db',
    color: '#fff',
    border: 'none',
    borderRadius: '5px',
    cursor: 'pointer',
  },
};

export default Settings;
