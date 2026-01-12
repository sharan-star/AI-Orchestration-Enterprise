/**
 * Model Manager Component
 * Displays model status and health information
 */

import React, { useState, useEffect } from 'react';
import { modelAPI } from '../services/api';

const ModelManager = () => {
    const [models, setModels] = useState([]);
    const [health, setHealth] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        loadModelData();
        // Refresh every 30 seconds
        const interval = setInterval(loadModelData, 30000);
        return () => clearInterval(interval);
    }, []);

    const loadModelData = async () => {
        try {
            setLoading(true);
            const [modelsRes, healthRes] = await Promise.all([
                modelAPI.getAll(),
                modelAPI.getHealth()
            ]);

            const modelsData = modelsRes.data.models || {};
            setModels(Object.entries(modelsData).map(([name, metadata]) => ({
                name,
                ...metadata
            })));

            setHealth(healthRes.data);
            setError(null);
        } catch (err) {
            setError(err.message);
            console.error('Error loading model data:', err);
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return (
            <div className="model-manager">
                <div className="loading">Loading model information...</div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="model-manager">
                <div className="error">Error: {error}</div>
            </div>
        );
    }

    return (
        <div className="model-manager">
            <h1>Model Management</h1>

            {health && (
                <div className="health-status">
                    <h2>AI Engine Health</h2>
                    <div className="health-info">
                        <p><strong>Status:</strong> 
                            <span className={`status-badge status-${health.ai_engine_health?.status || 'unknown'}`}>
                                {health.ai_engine_health?.status || 'Unknown'}
                            </span>
                        </p>
                        <p><strong>Models Loaded:</strong> {health.ai_engine_health?.models_loaded || 0}</p>
                        <p><strong>Workflows Available:</strong> {health.ai_engine_health?.workflows_available || 0}</p>
                    </div>
                </div>
            )}

            <div className="models-list">
                <h2>Registered Models</h2>
                {models.length > 0 ? (
                    <table className="models-table">
                        <thead>
                            <tr>
                                <th>Model Name</th>
                                <th>Status</th>
                                <th>Type</th>
                                <th>Loaded</th>
                                <th>Details</th>
                            </tr>
                        </thead>
                        <tbody>
                            {models.map((model, index) => (
                                <tr key={index}>
                                    <td>{model.name}</td>
                                    <td>
                                        <span className={`status-badge status-${model.status || 'unknown'}`}>
                                            {model.status || 'unknown'}
                                        </span>
                                    </td>
                                    <td>{model.type || 'N/A'}</td>
                                    <td>
                                        <span className={model.loaded ? 'status-loaded' : 'status-not-loaded'}>
                                            {model.loaded ? '✓' : '✗'}
                                        </span>
                                    </td>
                                    <td>
                                        <details>
                                            <summary>View Metadata</summary>
                                            <pre>{JSON.stringify(model, null, 2)}</pre>
                                        </details>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                ) : (
                    <p>No models registered</p>
                )}
            </div>
        </div>
    );
};

export default ModelManager;

