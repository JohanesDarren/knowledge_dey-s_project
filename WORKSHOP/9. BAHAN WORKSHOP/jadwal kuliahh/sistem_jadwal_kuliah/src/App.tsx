import React, { useState } from 'react';
import Login from './frontend/Login';
import Register from './frontend/Register';
import Dashboard from './frontend/Dashboard';
import { User } from './types';

type ViewState = 'login' | 'register' | 'dashboard';

export default function App() {
  const [currentUser, setCurrentUser] = useState<User | null>(() => {
    const saved = localStorage.getItem('mhs_session');
    try {
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  const [currentView, setCurrentView] = useState<ViewState>(() => {
    const saved = localStorage.getItem('mhs_session');
    return saved ? 'dashboard' : 'login';
  });

  const handleLogin = (user: User) => {
    localStorage.setItem('mhs_session', JSON.stringify(user));
    setCurrentUser(user);
    setCurrentView('dashboard');
  };

  const handleLogout = () => {
    localStorage.removeItem('mhs_session');
    setCurrentUser(null);
    setCurrentView('login');
  };

  return (
    <>
      {currentView === 'login' && (
        <Login 
          onLogin={handleLogin} 
          onNavigateRegister={() => setCurrentView('register')} 
        />
      )}
      {currentView === 'register' && (
        <Register 
          onRegister={() => setCurrentView('login')} 
          onNavigateLogin={() => setCurrentView('login')} 
        />
      )}
      {currentView === 'dashboard' && currentUser && (
        <Dashboard 
          currentUser={currentUser}
          onLogout={handleLogout} 
        />
      )}
    </>
  );
}
