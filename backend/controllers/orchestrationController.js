/**
 * Orchestration Controller
 * Handles orchestration requests and communicates with Python AI engine
 */

const axios = require('axios');
const { asyncHandler } = require('../middleware/errorHandler');

// Python AI engine API URL
const AI_ENGINE_URL = process.env.AI_ENGINE_URL || 'http://localhost:8000';

/**
 * Trigger orchestration workflow
 */
const triggerOrchestration = asyncHandler(async (req, res) => {
    const { request_type, data, request_id } = req.body;
    
    // Validate input
    if (!request_type || !data) {
        return res.status(400).json({
            success: false,
            error: {
                message: 'Missing required fields: request_type and data',
                status: 400
            }
        });
    }
    
    try {
        // Call Python AI engine
        const response = await axios.post(`${AI_ENGINE_URL}/orchestrate`, {
            request_type,
            data,
            request_id
        });
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        // Handle errors from Python API
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Orchestration failed',
                    status: error.response.status
                }
            });
        }
        
        // Handle network errors
        return res.status(503).json({
            success: false,
            error: {
                message: 'AI Engine service unavailable',
                status: 503,
                details: error.message
            }
        });
    }
});

/**
 * Get available workflows
 */
const getWorkflows = asyncHandler(async (req, res) => {
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/workflows`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Failed to fetch workflows',
                    status: error.response.status
                }
            });
        }
        
        return res.status(503).json({
            success: false,
            error: {
                message: 'AI Engine service unavailable',
                status: 503
            }
        });
    }
});

/**
 * Get specific workflow details
 */
const getWorkflow = asyncHandler(async (req, res) => {
    const { request_type } = req.params;
    
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/workflows/${request_type}`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Workflow not found',
                    status: error.response.status
                }
            });
        }
        
        return res.status(503).json({
            success: false,
            error: {
                message: 'AI Engine service unavailable',
                status: 503
            }
        });
    }
});

/**
 * Get orchestration statistics
 */
const getStatistics = asyncHandler(async (req, res) => {
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/statistics`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Failed to fetch statistics',
                    status: error.response.status
                }
            });
        }
        
        return res.status(503).json({
            success: false,
            error: {
                message: 'AI Engine service unavailable',
                status: 503
            }
        });
    }
});

module.exports = {
    triggerOrchestration,
    getWorkflows,
    getWorkflow,
    getStatistics
};

