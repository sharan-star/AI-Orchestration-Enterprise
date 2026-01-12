/**
 * Orchestration Routes
 * API routes for orchestration operations
 */

const express = require('express');
const router = express.Router();
const {
    triggerOrchestration,
    getWorkflows,
    getWorkflow,
    getStatistics
} = require('../controllers/orchestrationController');
const { authenticate } = require('../middleware/auth');

// All routes require authentication (optional in dev mode)
// router.use(authenticate);

// POST /api/orchestration - Trigger orchestration
router.post('/', triggerOrchestration);

// GET /api/orchestration/workflows - Get all workflows
router.get('/workflows', getWorkflows);

// GET /api/orchestration/workflows/:request_type - Get specific workflow
router.get('/workflows/:request_type', getWorkflow);

// GET /api/orchestration/statistics - Get statistics
router.get('/statistics', getStatistics);

module.exports = router;

