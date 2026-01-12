/**
 * Dashboard Component
 * Main dashboard displaying orchestration overview and statistics
 */

import React, { useState, useEffect } from 'react';
import { orchestrationAPI } from '../services/api';

const Dashboard = () => {
    const [statistics, setStatistics] = useState(null);
    const [workflows, setWorkflows] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        loadDashboardData();
        // Refresh every 30 seconds
        const interval = setInterval(loadDashboardData, 30000);
        return () => clearInterval(interval);
    }, []);

    const loadDashboardData = async () => {
        try {
            setLoading(true);
            setError(null);
            const [statsRes, workflowsRes] = await Promise.all([
                orchestrationAPI.getStatistics(),
                orchestrationAPI.getWorkflows()
            ]);

            setStatistics(statsRes.data || {});
            setWorkflows(Object.keys(workflowsRes.data?.workflows || {}));
        } catch (err) {
            setError(err.message || 'Failed to load dashboard data. Make sure backend services are running.');
            console.error('Error loading dashboard data:', err);
            // Set empty defaults so page still renders
            setStatistics({ total_executions: 0, average_execution_time_ms: 0 });
            setWorkflows([]);
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return (
            <div className="dashboard">
                <div className="loading">Loading dashboard...</div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="dashboard">
                <div className="error">Error: {error}</div>
            </div>
        );
    }

    const stats = statistics || {};
    const byRequestType = stats.by_request_type || {};
    const byDecision = stats.by_decision || {};

    return (
        <div className="dashboard">
            <h1>AI Orchestration Dashboard</h1>
            
            <div className="stats-grid">
                <div className="stat-card">
                    <h3>Total Executions</h3>
                    <p className="stat-value">{stats.total_executions || 0}</p>
                </div>
                
                <div className="stat-card">
                    <h3>Average Execution Time</h3>
                    <p className="stat-value">
                        {stats.average_execution_time_ms 
                            ? `${stats.average_execution_time_ms.toFixed(2)} ms`
                            : 'N/A'}
                    </p>
                </div>
                
                <div className="stat-card">
                    <h3>Available Workflows</h3>
                    <p className="stat-value">{workflows.length}</p>
                </div>
            </div>

            <div className="dashboard-sections">
                <div className="section">
                    <h2>Executions by Request Type</h2>
                    <div className="chart-container">
                        {Object.keys(byRequestType).length > 0 ? (
                            <ul className="chart-list">
                                {Object.entries(byRequestType).map(([type, count]) => (
                                    <li key={type} className="chart-item">
                                        <span className="chart-label">{type}</span>
                                        <span className="chart-value">{count}</span>
                                    </li>
                                ))}
                            </ul>
                        ) : (
                            <p>No data available</p>
                        )}
                    </div>
                </div>

                <div className="section">
                    <h2>Decisions Distribution</h2>
                    <div className="chart-container">
                        {Object.keys(byDecision).length > 0 ? (
                            <ul className="chart-list">
                                {Object.entries(byDecision).map(([decision, count]) => (
                                    <li key={decision} className="chart-item">
                                        <span className="chart-label">{decision}</span>
                                        <span className="chart-value">{count}</span>
                                    </li>
                                ))}
                            </ul>
                        ) : (
                            <p>No data available</p>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;

