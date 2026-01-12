/**
 * Home Page Component
 * Landing page with overview
 */

import React from 'react';
import { useNavigate } from 'react-router-dom';

const Home = () => {
    const navigate = useNavigate();

    const handleNavigate = (path) => {
        navigate(path);
    };

    return (
        <div className="home-page">
            <div className="hero">
                <h1>AI Orchestration Enterprise Framework</h1>
                <p className="subtitle">
                    Enterprise-grade AI orchestration system for managing multiple AI models, 
                    workflows, and decision automation
                </p>
            </div>

            <div className="features">
                <div className="feature-card">
                    <h3>Workflow Orchestration</h3>
                    <p>Manage and execute complex AI workflows with multiple models</p>
                    <button onClick={() => handleNavigate('/admin')} className="btn btn-primary">
                        View Workflows
                    </button>
                </div>

                <div className="feature-card">
                    <h3>Model Management</h3>
                    <p>Monitor and manage AI models in real-time</p>
                    <button onClick={() => handleNavigate('/admin')} className="btn btn-primary">
                        View Models
                    </button>
                </div>

                <div className="feature-card">
                    <h3>Execution Logs</h3>
                    <p>Track and analyze workflow execution history</p>
                    <button onClick={() => handleNavigate('/admin')} className="btn btn-primary">
                        View Logs
                    </button>
                </div>
            </div>

            <div className="info-section">
                <h2>System Architecture</h2>
                <div className="architecture-info">
                    <div className="arch-layer">
                        <h4>Frontend (React)</h4>
                        <p>Admin dashboard for monitoring and management</p>
                    </div>
                    <div className="arch-layer">
                        <h4>Backend (Node.js + Express)</h4>
                        <p>REST API layer for frontend communication</p>
                    </div>
                    <div className="arch-layer">
                        <h4>AI Engine (Python + FastAPI)</h4>
                        <p>Orchestration engine with ML models and rule engine</p>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Home;

