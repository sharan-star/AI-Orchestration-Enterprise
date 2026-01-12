/**
 * API Service
 * Handles all API calls to the backend
 */

// Vite uses import.meta.env instead of process.env
// Environment variables must be prefixed with VITE_
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:3000/api';

/**
 * Generic API request function
 */
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const config = {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers
        },
        ...options
    };

    try {
        const response = await fetch(url, config);
        
        // Check if response is ok before trying to parse JSON
        if (!response.ok) {
            let errorMessage = `HTTP ${response.status}: ${response.statusText}`;
            try {
                const data = await response.json();
                errorMessage = data.error?.message || data.detail || errorMessage;
            } catch (e) {
                // If JSON parse fails, use status text
            }
            throw new Error(errorMessage);
        }
        
        const data = await response.json();
        return data;
    } catch (error) {
        // If it's a network error (backend not running)
        if (error.name === 'TypeError' && error.message.includes('fetch')) {
            throw new Error('Cannot connect to backend. Make sure the backend server is running on http://localhost:3000');
        }
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Orchestration API
 */
export const orchestrationAPI = {
    /**
     * Trigger orchestration workflow
     */
    trigger: async (requestType, data, requestId = null) => {
        return apiRequest('/orchestration', {
            method: 'POST',
            body: JSON.stringify({
                request_type: requestType,
                data,
                request_id: requestId
            })
        });
    },

    /**
     * Get all available workflows
     */
    getWorkflows: async () => {
        return apiRequest('/orchestration/workflows');
    },

    /**
     * Get specific workflow details
     */
    getWorkflow: async (requestType) => {
        return apiRequest(`/orchestration/workflows/${requestType}`);
    },

    /**
     * Get orchestration statistics
     */
    getStatistics: async () => {
        return apiRequest('/orchestration/statistics');
    }
};

/**
 * Model API
 */
export const modelAPI = {
    /**
     * Get all models
     */
    getAll: async () => {
        return apiRequest('/models');
    },

    /**
     * Get specific model details
     */
    getOne: async (modelName) => {
        return apiRequest(`/models/${modelName}`);
    },

    /**
     * Get model health status
     */
    getHealth: async () => {
        return apiRequest('/models/health');
    }
};

/**
 * Log API
 */
export const logAPI = {
    /**
     * Get logs with optional filters
     */
    getLogs: async (filters = {}) => {
        const params = new URLSearchParams();
        if (filters.request_type) params.append('request_type', filters.request_type);
        if (filters.limit) params.append('limit', filters.limit);
        if (filters.start_date) params.append('start_date', filters.start_date);
        if (filters.end_date) params.append('end_date', filters.end_date);

        const queryString = params.toString();
        return apiRequest(`/logs${queryString ? `?${queryString}` : ''}`);
    },

    /**
     * Get specific log by request ID
     */
    getLogById: async (requestId) => {
        return apiRequest(`/logs/${requestId}`);
    }
};

export default {
    orchestrationAPI,
    modelAPI,
    logAPI
};

