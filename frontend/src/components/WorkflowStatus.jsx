/**
 * Workflow Status Component
 * Displays workflow execution status and allows triggering new workflows
 */

import React, { useState, useEffect } from 'react';
import { orchestrationAPI } from '../services/api';

const WorkflowStatus = () => {
    const [workflows, setWorkflows] = useState({});
    const [selectedWorkflow, setSelectedWorkflow] = useState('');
    const [inputData, setInputData] = useState('');
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    useEffect(() => {
        loadWorkflows();
    }, []);

    const loadWorkflows = async () => {
        try {
            const response = await orchestrationAPI.getWorkflows();
            setWorkflows(response.data.workflows || {});
        } catch (err) {
            setError(err.message);
            console.error('Error loading workflows:', err);
        }
    };

    const handleTrigger = async () => {
        if (!selectedWorkflow) {
            setError('Please select a workflow');
            return;
        }

        try {
            setLoading(true);
            setError(null);
            setResult(null);

            let data;
            try {
                data = JSON.parse(inputData || '{}');
            } catch (e) {
                throw new Error('Invalid JSON in input data');
            }

            const response = await orchestrationAPI.trigger(selectedWorkflow, data);
            setResult(response.data);
        } catch (err) {
            setError(err.message);
            console.error('Error triggering workflow:', err);
        } finally {
            setLoading(false);
        }
    };

    const getSampleData = (workflowType) => {
        const samples = {
            news_verification: {
                title: "Breaking: Major Scientific Discovery",
                content: "Scientists have made a groundbreaking discovery that will change everything.",
                source: "Science News",
                author: "Dr. Smith"
            },
            payment_processing: {
                amount: 5000,
                user_id: "user123",
                merchant: "Online Store",
                location: "domestic",
                ip_address: "192.168.1.1"
            },
            content_moderation: {
                text: "This is a great product! I love it so much."
            }
        };
        return JSON.stringify(samples[workflowType] || {}, null, 2);
    };

    const handleWorkflowChange = (e) => {
        const workflowType = e.target.value;
        setSelectedWorkflow(workflowType);
        setInputData(getSampleData(workflowType));
    };

    return (
        <div className="workflow-status">
            <h1>Workflow Orchestration</h1>

            <div className="workflow-controls">
                <div className="form-group">
                    <label>Select Workflow:</label>
                    <select 
                        value={selectedWorkflow} 
                        onChange={handleWorkflowChange}
                        className="form-control"
                    >
                        <option value="">-- Select Workflow --</option>
                        {Object.keys(workflows).map(workflowType => (
                            <option key={workflowType} value={workflowType}>
                                {workflows[workflowType].name || workflowType}
                            </option>
                        ))}
                    </select>
                </div>

                {selectedWorkflow && workflows[selectedWorkflow] && (
                    <div className="workflow-info">
                        <p><strong>Description:</strong> {workflows[selectedWorkflow].description}</p>
                    </div>
                )}

                <div className="form-group">
                    <label>Input Data (JSON):</label>
                    <textarea
                        value={inputData}
                        onChange={(e) => setInputData(e.target.value)}
                        className="form-control"
                        rows="10"
                        placeholder='{"key": "value"}'
                    />
                </div>

                <button 
                    onClick={handleTrigger} 
                    disabled={loading || !selectedWorkflow}
                    className="btn btn-primary"
                >
                    {loading ? 'Processing...' : 'Trigger Workflow'}
                </button>
            </div>

            {error && (
                <div className="alert alert-error">
                    <strong>Error:</strong> {error}
                </div>
            )}

            {result && (
                <div className="workflow-result">
                    <h2>Execution Result</h2>
                    <div className="result-info">
                        <p><strong>Request ID:</strong> {result.request_id}</p>
                        <p><strong>Status:</strong> {result.status}</p>
                        <p><strong>Final Decision:</strong> 
                            <span className={`decision-badge decision-${result.final_decision?.toLowerCase()}`}>
                                {result.final_decision}
                            </span>
                        </p>
                        <p><strong>Execution Time:</strong> {result.execution_time_ms} ms</p>
                    </div>

                    <div className="workflow-steps">
                        <h3>Workflow Steps:</h3>
                        {result.workflow_results?.map((step, index) => (
                            <div key={index} className="workflow-step">
                                <h4>Step {index + 1}: {step.step}</h4>
                                <p><strong>Prediction:</strong> {step.prediction?.toFixed(4)}</p>
                                <p><strong>Decision:</strong> 
                                    <span className={`decision-badge decision-${step.decision?.toLowerCase()}`}>
                                        {step.decision}
                                    </span>
                                </p>
                                <p><strong>Reason:</strong> {step.reason}</p>
                                {step.metadata && Object.keys(step.metadata).length > 0 && (
                                    <details>
                                        <summary>Metadata</summary>
                                        <pre>{JSON.stringify(step.metadata, null, 2)}</pre>
                                    </details>
                                )}
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
};

export default WorkflowStatus;

