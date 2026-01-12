/**
 * Log Controller
 * Handles log retrieval requests
 */

const axios = require('axios');
const { asyncHandler } = require('../middleware/errorHandler');

// Python AI engine API URL
const AI_ENGINE_URL = process.env.AI_ENGINE_URL || 'http://localhost:8000';

/**
 * Get workflow execution logs
 */
const getLogs = asyncHandler(async (req, res) => {
    const { request_type, limit, start_date, end_date } = req.query;
    
    try {
        const params = {};
        if (request_type) params.request_type = request_type;
        if (limit) params.limit = parseInt(limit);
        if (start_date) params.start_date = start_date;
        if (end_date) params.end_date = end_date;
        
        const response = await axios.get(`${AI_ENGINE_URL}/logs`, { params });
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Failed to fetch logs',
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
 * Get specific log by request ID
 */
const getLogById = asyncHandler(async (req, res) => {
    const { request_id } = req.params;
    
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/logs/${request_id}`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Log not found',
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
    getLogs,
    getLogById
};

