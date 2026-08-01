import React, { useState } from 'react';
import { Routes, Route, Navigate, useLocation } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { ExpenseProvider } from './context/ExpenseContext';
import { ThemeProvider } from './context/ThemeContext';
import ProtectedRoute from './components/ProtectedRoute';
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import Register from './pages/Register';
import VerifyOTP from './pages/VerifyOTP';
import Login from './pages/Login';
import VerifyLoginOTP from './pages/VerifyLoginOTP';
import Dashboard from './pages/Dashboard';
import AddExpense from './pages/AddExpense';
import Profile from './pages/Profile';
import NotFound from './pages/NotFound';

const AppLayout = ({ children }) => {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);

  return (
    <div className="min-h-screen flex flex-col bg-slate-50 dark:bg-slate-900 transition-colors">
      <Navbar onOpenMobileMenu={() => setIsMobileMenuOpen(true)} />
      
      <div className="flex-1 flex max-w-7xl w-full mx-auto">
        <Sidebar
          isOpen={isMobileMenuOpen}
          onClose={() => setIsMobileMenuOpen(false)}
          onOpenAddModal={() => setIsAddModalOpen(true)}
        />
        
        <main className="flex-1 p-4 sm:p-6 lg:p-8 overflow-x-hidden">
          {React.cloneElement(children, {
            isAddModalOpen,
            onToggleAddModal: () => setIsAddModalOpen(prev => !prev)
          })}
        </main>
      </div>
    </div>
  );
};

const App = () => {
  return (
    <ThemeProvider>
      <AuthProvider>
        <ExpenseProvider>
          <Routes>
            {/* Public Auth Routes */}
            <Route path="/register" element={<Register />} />
            <Route path="/register/verify" element={<VerifyOTP />} />
            <Route path="/login" element={<Login />} />
            <Route path="/login/verify" element={<VerifyLoginOTP />} />

            {/* Protected Routes */}
            <Route
              path="/dashboard"
              element={
                <ProtectedRoute>
                  <AppLayout>
                    <Dashboard />
                  </AppLayout>
                </ProtectedRoute>
              }
            />
            <Route
              path="/add-expense"
              element={
                <ProtectedRoute>
                  <AppLayout>
                    <AddExpense />
                  </AppLayout>
                </ProtectedRoute>
              }
            />
            <Route
              path="/profile"
              element={
                <ProtectedRoute>
                  <AppLayout>
                    <Profile />
                  </AppLayout>
                </ProtectedRoute>
              }
            />

            {/* Redirect / to dashboard or login */}
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="*" element={<NotFound />} />
          </Routes>
        </ExpenseProvider>
      </AuthProvider>
    </ThemeProvider>
  );
};

export default App;
