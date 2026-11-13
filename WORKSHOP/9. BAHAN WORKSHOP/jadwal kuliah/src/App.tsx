/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState } from 'react';
import Login from './frontend/Login';
import Register from './frontend/Register';
import Dashboard from './frontend/Dashboard';

type ViewState = 'login' | 'register' | 'dashboard';

export default function App() {
  const [currentView, setCurrentView] = useState<ViewState>('login');

  return (
    <>
      {currentView === 'login' && (
        <Login 
          onLogin={() => setCurrentView('dashboard')} 
          onNavigateRegister={() => setCurrentView('register')} 
        />
      )}
      {currentView === 'register' && (
        <Register 
          onRegister={() => setCurrentView('login')} 
          onNavigateLogin={() => setCurrentView('login')} 
        />
      )}
      {currentView === 'dashboard' && (
        <Dashboard 
          onLogout={() => setCurrentView('login')} 
        />
      )}
    </>
  );
}

