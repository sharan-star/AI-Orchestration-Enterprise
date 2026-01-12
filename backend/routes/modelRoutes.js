/**
 * Model Routes
 * API routes for model management
 */

const express = require('express');
const router = express.Router();
const {
    getModels,
    getModel,
    getModelHealth
} = require('../controllers/modelController');
const { authenticate } = require('../middleware/auth');

// All routes require authentication (optional in dev mode)
// router.use(authenticate);

// GET /api/models - Get all models
router.get('/', getModels);

// GET /api/models/health - Get model health status
router.get('/health', getModelHealth);

// GET /api/models/:model_name - Get specific model
router.get('/:model_name', getModel);

module.exports = router;

