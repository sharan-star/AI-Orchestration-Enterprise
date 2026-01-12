# AI Orchestration Enterprise Framework

## Design and Implementation of an AI Orchestration Framework for Enterprise Decision Automation

**Final Year Major Project**

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Technology Stack](#technology-stack)
4. [Project Structure](#project-structure)
5. [Features](#features)
6. [Installation & Setup](#installation--setup)
7. [Usage Guide](#usage-guide)
8. [API Documentation](#api-documentation)
9. [Workflow Examples](#workflow-examples)
10. [Viva Explanation](#viva-explanation)

---

## 🎯 Project Overview

This project implements an enterprise-grade AI orchestration system that manages multiple AI models, workflows, business rules, and decision automation. The system provides a complete solution for orchestrating AI models in sequential workflows, applying business rules, and making automated decisions.

### Key Capabilities

- **Multi-Model Orchestration**: Chain multiple AI models in sequential workflows
- **Business Rule Engine**: Apply enterprise rules to model predictions
- **Workflow Management**: Define and execute complex workflows
- **Real-time Monitoring**: Dashboard for monitoring workflows and models
- **Comprehensive Logging**: Track all decisions and executions
- **RESTful APIs**: Full API support for integration

---

## 🏗️ Architecture

The system follows a three-tier architecture:

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend Layer                       │
│              React Admin Dashboard                       │
│  (Dashboard, Workflows, Models, Logs Views)             │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/REST
┌────────────────────▼────────────────────────────────────┐
│                  Backend Layer                          │
│            Node.js + Express API                        │
│  (Routes, Controllers, Middleware, Error Handling)      │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/REST
┌────────────────────▼────────────────────────────────────┐
│                  AI Engine Layer                        │
│         Python + FastAPI Orchestration Engine          │
│  (Orchestrator, Workflows, Rules, Models, Logger)      │
└─────────────────────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                  Data Layer                             │
│         JSON Files / MongoDB                            │
│  (Workflow Logs, Model Metadata)                       │
└─────────────────────────────────────────────────────────┘
```

### Component Breakdown

1. **Frontend (React)**
   - Admin dashboard for monitoring and management
   - Real-time workflow execution
   - Model status monitoring
   - Log viewing and analysis

2. **Backend (Node.js + Express)**
   - REST API layer
   - Request routing and validation
   - Communication with Python AI engine
   - Error handling and middleware

3. **AI Engine (Python + FastAPI)**
   - **Orchestrator**: Main coordination engine
   - **Workflow Manager**: Defines and manages workflows
   - **Rule Engine**: Applies business rules to predictions
   - **Model Registry**: Loads and manages ML models
   - **Data Preprocessor**: Handles data transformation
   - **Logger**: Tracks all executions and decisions

---

## 🛠️ Technology Stack

### Backend
- **Node.js** (v14+)
- **Express.js** - Web framework
- **Axios** - HTTP client for Python API communication

### AI Engine
- **Python** (3.8+)
- **FastAPI** - Modern Python web framework
- **Scikit-learn** - Machine learning models
- **Pickle** - Model serialization

### Frontend
- **React** (18+)
- **React Router** - Client-side routing
- **Vite** - Build tool and dev server

### Database
- **JSON Files** - For logs and metadata (can be replaced with MongoDB)

---

## 📁 Project Structure

```
AI-Orchestration-Enterprise/
│
├── backend/                    # Node.js Backend
│   ├── server.js              # Main Express server
│   ├── routes/                 # API routes
│   │   ├── orchestrationRoutes.js
│   │   ├── modelRoutes.js
│   │   └── logRoutes.js
│   ├── controllers/           # Request handlers
│   │   ├── orchestrationController.js
│   │   ├── modelController.js
│   │   └── logController.js
│   ├── middleware/            # Express middleware
│   │   ├── auth.js
│   │   └── errorHandler.js
│   └── config/                # Configuration
│       └── db.js
│
├── ai_engine/                  # Python AI Engine
│   ├── api_server.py          # FastAPI server
│   ├── orchestrator.py        # Main orchestrator
│   ├── workflow_manager.py     # Workflow definitions
│   ├── rule_engine.py         # Business rules
│   ├── model_registry.py      # Model management
│   ├── data_preprocessing.py  # Data transformation
│   ├── logger.py              # Logging system
│   └── models/                # ML model files (.pkl)
│       ├── fake_news_model.pkl
│       ├── sentiment_model.pkl
│       └── fraud_model.pkl
│
├── frontend/                   # React Frontend
│   └── src/
│       ├── components/        # React components
│       │   ├── Dashboard.jsx
│       │   ├── WorkflowStatus.jsx
│       │   └── ModelManager.jsx
│       ├── pages/             # Page components
│       │   ├── Home.jsx
│       │   └── Admin.jsx
│       ├── services/          # API services
│       │   └── api.js
│       ├── App.jsx            # Main app component
│       └── App.css            # Styles
│
├── database/                   # Data storage
│   ├── workflow_logs.json     # Execution logs
│   └── model_metadata.json    # Model metadata
│
├── requirements.txt            # Python dependencies
├── backend/package.json        # Node.js dependencies
├── frontend/package.json       # React dependencies
└── README.md                   # This file
```

---

## ✨ Features

### Enterprise-Grade Features (For Viva Demonstration)

**Advanced Patterns Implemented:**
- ✅ **Circuit Breaker Pattern** - Prevents cascading failures
- ✅ **Retry Pattern with Exponential Backoff** - Handles transient failures
- ✅ **Saga/Compensation Pattern** - Distributed transaction management
- ✅ **Workflow Versioning** - Multiple versions with lifecycle management
- ✅ **Enhanced Input Validation** - Multi-level validation strategy
- ✅ **Step Dependency Management** - Complex workflow support
- ✅ **Enhanced Rule Engine** - Dynamic configuration and audit trail
- ✅ **Performance Metrics & Monitoring** - Comprehensive observability
- ✅ **Timeout Management** - Per-step and workflow-level timeouts
- ✅ **Comprehensive Error Handling** - Multi-level error recovery

**See `ENTERPRISE_FEATURES.md` and `VIVA_EXPLANATION.md` for detailed explanations.**

### 1. Workflow Orchestration
- Define workflows with multiple AI models
- Sequential model execution with dependency management
- Conditional workflow steps and branching
- Early termination on BLOCK/REJECT decisions
- Workflow versioning and lifecycle management
- SLA tracking and enforcement

### 2. Business Rule Engine
- Apply rules to model predictions with priority support
- Make automated decisions (ALLOW, BLOCK, REJECT, REVIEW, ESCALATE)
- Dynamic configurable thresholds (no code deployment needed)
- Custom rule support with versioning
- Rule caching for performance optimization
- Comprehensive audit trail for compliance
- Confidence score calculation

### 3. Model Management
- Dynamic model loading from pickle files
- Model registry with metadata
- Health monitoring
- Fallback dummy models for demonstration

### 4. Data Preprocessing
- Text preprocessing for NLP models
- Payment data transformation
- Model-specific preprocessing
- Data validation

### 5. Logging & Monitoring
- Complete execution logs with context
- Request tracking and lifecycle management
- Comprehensive statistics and analytics
- Real-time dashboard updates
- Performance metrics tracking
- Circuit breaker state monitoring
- Active workflow tracking
- Model usage statistics
- SLA compliance monitoring

### 6. RESTful APIs
- FastAPI for Python engine
- Express.js for Node.js backend
- Comprehensive error handling
- CORS support

---

## 🚀 Installation & Setup

### Prerequisites

- **Node.js** (v14 or higher)
- **Python** (3.8 or higher)
- **npm** or **yarn**
- **pip**

### Step 1: Clone and Navigate

```bash
cd AI-Orchestration-Enterprise
```

### Step 2: Setup Python AI Engine

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Navigate to ai_engine directory
cd ai_engine
```

### Step 3: Setup Node.js Backend

```bash
# Navigate to backend directory
cd backend

# Install dependencies
npm install

# Return to root
cd ..
```

### Step 4: Setup React Frontend

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Return to root
cd ..
```

---

## 🎮 Usage Guide

### Starting the Services

#### Terminal 1: Start Python AI Engine

```bash
cd ai_engine
python api_server.py
```

The AI engine will start on `http://localhost:8000`

#### Terminal 2: Start Node.js Backend

```bash
cd backend
npm start
```

The backend will start on `http://localhost:3000`

#### Terminal 3: Start React Frontend

```bash
cd frontend
npm run dev
```

The frontend will start on `http://localhost:5173`

### Accessing the Application

1. Open browser: `http://localhost:5173`
2. Navigate to **Admin Dashboard** from the navigation
3. Use the dashboard to:
   - View statistics and overview
   - Trigger workflows
   - Monitor models
   - View execution logs

---

## 📡 API Documentation

### Node.js Backend APIs

Base URL: `http://localhost:3000/api`

#### Orchestration APIs

**POST** `/orchestration`
- Trigger a workflow execution
- Body: `{ "request_type": "news_verification", "data": {...} }`

**GET** `/orchestration/workflows`
- Get all available workflows

**GET** `/orchestration/workflows/:request_type`
- Get specific workflow details

**GET** `/orchestration/statistics`
- Get orchestration statistics

#### Model APIs

**GET** `/models`
- Get all registered models

**GET** `/models/:model_name`
- Get specific model details

**GET** `/models/health`
- Get model health status

#### Log APIs

**GET** `/logs`
- Get execution logs (supports query params: `request_type`, `limit`, `start_date`, `end_date`)

**GET** `/logs/:request_id`
- Get specific log by request ID

### Python AI Engine APIs

Base URL: `http://localhost:8000`

All endpoints from Node.js backend are also available directly from Python engine.

---

## 🔄 Workflow Examples

### 1. News Verification Workflow

**Request Type**: `news_verification`

**Workflow Steps**:
1. Fake News Detection Model
2. Sentiment Analysis Model (if fake_news passes)

**Input Data**:
```json
{
  "title": "Breaking: Major Scientific Discovery",
  "content": "Scientists have made a groundbreaking discovery...",
  "source": "Science News",
  "author": "Dr. Smith"
}
```

**Output**:
- Fake news prediction score
- Sentiment analysis score
- Final decision (ALLOW/BLOCK/REVIEW)

### 2. Payment Processing Workflow

**Request Type**: `payment_processing`

**Workflow Steps**:
1. Fraud Detection Model

**Input Data**:
```json
{
  "amount": 5000,
  "user_id": "user123",
  "merchant": "Online Store",
  "location": "domestic",
  "ip_address": "192.168.1.1"
}
```

**Output**:
- Fraud prediction score
- Final decision (ALLOW/REJECT/REVIEW)

### 3. Content Moderation Workflow

**Request Type**: `content_moderation`

**Workflow Steps**:
1. Sentiment Analysis Model

**Input Data**:
```json
{
  "text": "This is a great product! I love it so much."
}
```

**Output**:
- Sentiment score
- Final decision (ALLOW/BLOCK/REVIEW)

---

## 🎓 Viva Explanation

### Architecture Explanation

**Q: Explain the three-tier architecture.**

**A:** The system uses a three-tier architecture:
1. **Presentation Layer (React)**: User interface for monitoring and management
2. **Application Layer (Node.js)**: Business logic and API routing
3. **Data/Processing Layer (Python)**: AI orchestration and model execution

This separation ensures:
- **Scalability**: Each layer can scale independently
- **Maintainability**: Clear separation of concerns
- **Technology Flexibility**: Best tool for each layer

### Orchestration Flow

**Q: How does the orchestration work?**

**A:** 
1. **Request Received**: Frontend/API sends request with `request_type` and `data`
2. **Workflow Selection**: Orchestrator retrieves workflow definition
3. **Sequential Execution**: For each step in workflow:
   - Preprocess data for the model
   - Load model from registry
   - Make prediction
   - Apply business rules
   - Check if workflow should stop (BLOCK/REJECT)
4. **Final Decision**: Determine final decision from workflow results
5. **Logging**: Log complete execution with all details

### Rule Engine Logic

**Q: How are business rules applied?**

**A:**
- Each model prediction is evaluated against predefined rules
- Rules check prediction scores against thresholds
- Decisions are made: ALLOW, BLOCK, REJECT, REVIEW, CONTINUE
- Workflow stops early if BLOCK or REJECT decision is made
- Rules are configurable and can be customized per model

### Model Registry

**Q: How are models managed?**

**A:**
- Models are stored as pickle files
- Registry loads models dynamically on demand
- Metadata tracks model status, type, and version
- Fallback dummy models for demonstration
- In production, models would be loaded from actual trained files

### Data Preprocessing

**Q: Why is preprocessing important?**

**A:**
- Different models require different input formats
- Text models need cleaned/normalized text
- Payment models need structured data
- Preprocessing ensures consistent, valid inputs
- Improves model prediction accuracy

### Logging System

**Q: What is logged and why?**

**A:**
- **Complete workflow executions**: For audit and debugging
- **Model predictions**: For analysis and improvement
- **Decisions made**: For compliance and transparency
- **Execution times**: For performance monitoring
- **Statistics**: For business intelligence

---

## 🔧 Configuration

### Environment Variables

Create `.env` files in respective directories:

**Backend (.env)**:
```
PORT=3000
AI_ENGINE_URL=http://localhost:8000
NODE_ENV=development
API_KEY=demo-api-key-12345
```

**Frontend (.env)**:
```
# Note: Vite uses VITE_ prefix instead of REACT_APP_
VITE_API_URL=http://localhost:3000/api
```

**AI Engine (.env)**:
```
PORT=8000
MODELS_DIR=./models
LOG_FILE=../database/workflow_logs.json
```

---

## 📊 Key Metrics

The system tracks:
- Total workflow executions
- Average execution time
- Executions by request type
- Decisions distribution (ALLOW, BLOCK, REJECT, etc.)
- Model health status

---

## 🚧 Future Enhancements

1. **Real ML Models**: Replace dummy models with actual trained models
2. **MongoDB Integration**: Replace JSON files with MongoDB
3. **Authentication**: Implement JWT-based authentication
4. **WebSocket Support**: Real-time updates to dashboard
5. **Model Training Pipeline**: Automated model retraining
6. **A/B Testing**: Compare different model versions
7. **Advanced Analytics**: ML-based insights and recommendations

---

## 📝 Notes

- **Dummy Models**: Currently using dummy models for demonstration. In production, replace with actual trained models.
- **JSON Storage**: Using JSON files for simplicity. Can be replaced with MongoDB.
- **Authentication**: Basic authentication implemented. Enhance for production use.
- **Error Handling**: Comprehensive error handling throughout the system.

---

## 👥 Project Information

**Project Type**: Final Year Major Project  
**Domain**: Enterprise AI Orchestration  
**Technology**: Full-Stack (React, Node.js, Python)  
**Year**: 2024

---

## 📄 License

This project is created for educational purposes as a final year major project.

---

## 🙏 Acknowledgments

- FastAPI for excellent Python web framework
- React team for the amazing frontend library
- Express.js for robust Node.js framework
- Scikit-learn for machine learning capabilities

---

**For questions or issues, please refer to the inline code comments for detailed explanations.**

