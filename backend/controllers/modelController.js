/**
 * Model Controller
 * Handles model management requests
 */

const axios = require('axios');
const { asyncHandler } = require('../middleware/errorHandler');

// Python AI engine API URL
const AI_ENGINE_URL = process.env.AI_ENGINE_URL || 'http://localhost:8000';

/**
 * Get all models
 */
const getModels = asyncHandler(async (req, res) => {
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/models`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Failed to fetch models',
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
 * Get specific model details
 */
const getModel = asyncHandler(async (req, res) => {
    const { model_name } = req.params;
    
    try {
        const response = await axios.get(`${AI_ENGINE_URL}/models/${model_name}`);
        
        res.json({
            success: true,
            data: response.data
        });
    } catch (error) {
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                error: {
                    message: error.response.data.detail || 'Model not found',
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
 * Get model health status
 */
const getModelHealth = asyncHandler(async (req, res) => {
    try {
        const healthResponse = await axios.get(`${AI_ENGINE_URL}/health`);
        const modelsResponse = await axios.get(`${AI_ENGINE_URL}/models`);
        
        const models = modelsResponse.data.models || {};
        const modelStatuses = Object.keys(models).map(modelName => ({
            name: modelName,
            status: models[modelName].loaded ? 'loaded' : 'not_loaded',
            metadata: models[modelName]
        }));
        
        res.json({
            success: true,
            data: {
                ai_engine_health: healthResponse.data,
                models: modelStatuses
            }
        });
    } catch (error) {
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
    getModels,
    getModel,
    getModelHealth
};

