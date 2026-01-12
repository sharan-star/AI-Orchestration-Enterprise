/**
 * Admin Page Component
 * Main admin dashboard with navigation
 */

import React, { useState } from 'react';
import Dashboard from '../components/Dashboard';
import WorkflowStatus from '../components/WorkflowStatus';
import ModelManager from '../components/ModelManager';
import { logAPI } from '../services/api';

const Admin = () => {
    const [activeTab, setActiveTab] = useState('dashboard');
    const [logs, setLogs] = useState([]);
    const [logsLoading, setLogsLoading] = useState(false);
    const [logsError, setLogsError] = useState(null);

    const loadLogs = async () => {
        try {
            setLogsLoading(true);
            setLogsError(null);
            const response = await logAPI.getLogs({ limit: 50 });
            setLogs(response.data.logs || []);
        } catch (err) {
            setLogsError(err.message);
            console.error('Error loading logs:', err);
        } finally {
            setLogsLoading(false);
        }
    };

    React.useEffect(() => {
        if (activeTab === 'logs') {
            loadLogs();
        }
    }, [activeTab]);

    const renderContent = () => {
        switch (activeTab) {
            case 'dashboard':
                return <Dashboard />;
            case 'workflows':
                return <WorkflowStatus />;
            case 'models':
                return <ModelManager />;
            case 'logs':
                return (
                    <div className="logs-view">
                        <h1>Execution Logs</h1>
                        <button onClick={loadLogs} className="btn btn-secondary">
                            Refresh Logs
                        </button>
                        {logsLoading && <p>Loading logs...</p>}
                        {logsError && <div className="alert alert-error">Error: {logsError}</div>}
                        {logs.length > 0 ? (
                            <table className="logs-table">
                                <thead>
                                    <tr>
                                        <th>Request ID</th>
                                        <th>Timestamp</th>
                                        <th>Request Type</th>
                                        <th>Final Decision</th>
                                        <th>Execution Time</th>
                                        <th>Details</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {logs.map((log, index) => (
                                        <tr key={index}>
                                            <td>{log.request_id}</td>
                                            <td>{new Date(log.timestamp).toLocaleString()}</td>
                                            <td>{log.request_type}</td>
                                            <td>
                                                <span className={`decision-badge decision-${log.final_decision?.toLowerCase()}`}>
                                                    {log.final_decision}
                                                </span>
                                            </td>
                                            <td>{log.execution_time_ms} ms</td>
                                            <td>
                                                <details>
                                                    <summary>View</summary>
                                                    <pre>{JSON.stringify(log, null, 2)}</pre>
                                                </details>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        ) : (
                            !logsLoading && <p>No logs available</p>
                        )}
                    </div>
                );
            default:
                return <Dashboard />;
        }
    };

    return (
        <div className="admin-page">
            <nav className="admin-nav">
                <button
                    className={activeTab === 'dashboard' ? 'active' : ''}
                    onClick={() => setActiveTab('dashboard')}
                >
                    Dashboard
                </button>
                <button
                    className={activeTab === 'workflows' ? 'active' : ''}
                    onClick={() => setActiveTab('workflows')}
                >
                    Workflows
                </button>
                <button
                    className={activeTab === 'models' ? 'active' : ''}
                    onClick={() => setActiveTab('models')}
                >
                    Models
                </button>
                <button
                    className={activeTab === 'logs' ? 'active' : ''}
                    onClick={() => setActiveTab('logs')}
                >
                    Logs
                </button>
            </nav>

            <div className="admin-content">
                {renderContent()}
            </div>
        </div>
    );
};

export default Admin;

