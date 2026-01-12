/**
 * Main Entry Point
 * React application entry point
 */

import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

console.log('React app starting...');

try {
    const rootElement = document.getElementById('root');
    
    if (!rootElement) {
        console.error('Root element not found! Make sure index.html has <div id="root"></div>');
        throw new Error('Root element not found');
    }
    
    const root = ReactDOM.createRoot(rootElement);
    
    root.render(
        <React.StrictMode>
            <App />
        </React.StrictMode>
    );
    
    console.log('React app rendered successfully!');
} catch (error) {
    console.error('Error rendering React app:', error);
    document.body.innerHTML = `
        <div style="padding: 2rem; font-family: Arial;">
            <h1>Error Loading Application</h1>
            <p>${error.message}</p>
            <p>Check the browser console (F12) for more details.</p>
        </div>
    `;
}

