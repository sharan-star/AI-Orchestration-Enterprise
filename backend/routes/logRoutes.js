/**
 * Log Routes
 * API routes for log retrieval
 */

const express = require('express');
const router = express.Router();
const {
    getLogs,
    getLogById
} = require('../controllers/logController');
const { authenticate } = require('../middleware/auth');

// All routes require authentication (optional in dev mode)
// router.use(authenticate);

// GET /api/logs - Get logs with optional filters
router.get('/', getLogs);

// GET /api/logs/:request_id - Get specific log by request ID
router.get('/:request_id', getLogById);

module.exports = router;

