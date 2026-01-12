/**
 * Express Server
 * Main server file for Node.js backend
 */

const express = require('express');
const cors = require('cors');
const { errorHandler, notFoundHandler } = require('./middleware/errorHandler');

// Import routes
const orchestrationRoutes = require('./routes/orchestrationRoutes');
const modelRoutes = require('./routes/modelRoutes');
const logRoutes = require('./routes/logRoutes');

// Initialize Express app
const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors()); // Enable CORS for all routes
app.use(express.json()); // Parse JSON request bodies
app.use(express.urlencoded({ extended: true })); // Parse URL-encoded bodies

// Request logging middleware
app.use((req, res, next) => {
    console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
    next();
});

// Health check endpoint
app.get('/health', (req, res) => {
    res.json({
        status: 'healthy',
        service: 'AI Orchestration Backend',
        timestamp: new Date().toISOString()
    });
});

// API routes
app.use('/api/orchestration', orchestrationRoutes);
app.use('/api/models', modelRoutes);
app.use('/api/logs', logRoutes);

// Root endpoint
app.get('/', (req, res) => {
    res.json({
        service: 'AI Orchestration Enterprise Backend',
        version: '1.0.0',
        endpoints: {
            orchestration: '/api/orchestration',
            models: '/api/models',
            logs: '/api/logs',
            health: '/health'
        }
    });
});

// 404 handler
app.use(notFoundHandler);

// Error handler (must be last)
app.use(errorHandler);

// Start server
app.listen(PORT, () => {
    console.log(`
╔══════════════════════════════════════════════════════════╗
║   AI Orchestration Enterprise Backend                   ║
║   Server running on http://localhost:${PORT}              ║
║   Environment: ${process.env.NODE_ENV || 'development'}                    ║
╚══════════════════════════════════════════════════════════╝
    `);
});

module.exports = app;

