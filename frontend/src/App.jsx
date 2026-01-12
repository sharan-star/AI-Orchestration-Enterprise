/**
 * Main App Component
 * Root component with routing
 */

import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import Admin from './pages/Admin';
import ErrorBoundary from './ErrorBoundary';
import './App.css';

function Navigation() {
    return (
        <header className="app-header">
            <nav className="main-nav">
                <Link to="/" className="logo" style={{textDecoration: 'none', color: 'white', fontSize: '1.5rem', fontWeight: 'bold'}}>
                    AI Orchestration Enterprise
                </Link>
                <div className="nav-links">
                    <Link to="/" style={{textDecoration: 'none', color: 'white', padding: '0.5rem 1rem', borderRadius: '4px'}}>Home</Link>
                    <Link to="/admin" style={{textDecoration: 'none', color: 'white', padding: '0.5rem 1rem', borderRadius: '4px'}}>Admin Dashboard</Link>
                </div>
            </nav>
        </header>
    );
}

function App() {
    return (
        <ErrorBoundary>
            <Router>
                <div className="app">
                    <Navigation />

                    <main className="app-main">
                        <Routes>
                            <Route path="/" element={<Home />} />
                            <Route path="/admin" element={<Admin />} />
                            <Route path="/admin/:tab" element={<Admin />} />
                        </Routes>
                    </main>

                    <footer className="app-footer">
                        <p>&copy; 2024 AI Orchestration Enterprise Framework. Final Year Major Project.</p>
                    </footer>
                </div>
            </Router>
        </ErrorBoundary>
    );
}

export default App;
