"""
FastAPI Server for AI Orchestration Engine
Exposes REST API endpoints for orchestration services
"""

import sys
import os
from pathlib import Path

# Add the ai_engine directory to Python path
# This ensures imports work regardless of where the script is run from
current_dir = Path(__file__).parent
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import uvicorn

from orchestrator import orchestrator
from logger import orchestration_logger
from model_registry import model_registry
from workflow_manager import WorkflowManager


# Initialize FastAPI app
app = FastAPI(
    title="AI Orchestration Engine API",
    description="Enterprise AI Orchestration Framework API",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models for request/response
class OrchestrationRequest(BaseModel):
    """Request model for orchestration"""
    request_type: str
    data: Dict[str, Any]
    request_id: Optional[str] = None


class OrchestrationResponse(BaseModel):
    """Response model for orchestration"""
    request_id: str
    status: str
    request_type: Optional[str] = None
    workflow_name: Optional[str] = None
    workflow_results: Optional[List[Dict[str, Any]]] = None
    final_decision: Optional[str] = None
    execution_time_ms: Optional[float] = None
    workflow_stopped_early: Optional[bool] = None
    error: Optional[str] = None


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "AI Orchestration Engine API",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "models_loaded": len(model_registry.list_models()),
        "workflows_available": len(orchestrator.get_available_workflows())
    }


@app.post("/orchestrate", response_model=OrchestrationResponse)
async def orchestrate(request: OrchestrationRequest):
    """
    Main orchestration endpoint
    
    Args:
        request: Orchestration request with request_type and data
        
    Returns:
        Orchestration results with predictions and decisions
    """
    try:
        result = orchestrator.orchestrate(
            request_type=request.request_type,
            data=request.data,
            request_id=request.request_id
        )
        
        return OrchestrationResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/workflows")
async def get_workflows():
    """
    Get list of available workflows
    
    Returns:
        Dictionary of available workflows
    """
    return {
        "workflows": orchestrator.get_available_workflows()
    }


@app.get("/workflows/{request_type}")
async def get_workflow(request_type: str):
    """
    Get details of a specific workflow
    
    Args:
        request_type: Type of workflow
        
    Returns:
        Workflow definition
    """
    workflow = orchestrator.workflow_manager.get_workflow(request_type)
    if not workflow:
        raise HTTPException(status_code=404, detail=f"Workflow '{request_type}' not found")
    
    return {"workflow": workflow}


@app.get("/models")
async def get_models():
    """
    Get status of all models
    
    Returns:
        Dictionary with model status information
    """
    return {
        "models": orchestrator.get_model_status()
    }


@app.get("/models/{model_name}")
async def get_model(model_name: str):
    """
    Get details of a specific model
    
    Args:
        model_name: Name of the model
        
    Returns:
        Model metadata
    """
    models = orchestrator.get_model_status()
    if model_name not in models:
        raise HTTPException(status_code=404, detail=f"Model '{model_name}' not found")
    
    return {
        "model_name": model_name,
        "metadata": models[model_name]
    }


@app.get("/logs")
async def get_logs(
    request_type: Optional[str] = None,
    limit: int = 100,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    """
    Get workflow execution logs
    
    Args:
        request_type: Filter by request type
        limit: Maximum number of logs to return
        start_date: Start date filter (ISO format)
        end_date: End date filter (ISO format)
        
    Returns:
        List of log entries
    """
    logs = orchestration_logger.get_logs(
        request_type=request_type,
        limit=limit,
        start_date=start_date,
        end_date=end_date
    )
    
    return {
        "logs": logs,
        "count": len(logs)
    }


@app.get("/logs/{request_id}")
async def get_log_by_id(request_id: str):
    """
    Get a specific log entry by request ID
    
    Args:
        request_id: Request identifier
        
    Returns:
        Log entry
    """
    log = orchestration_logger.get_log_by_request_id(request_id)
    if not log:
        raise HTTPException(status_code=404, detail=f"Log with request_id '{request_id}' not found")
    
    return {"log": log}


@app.get("/statistics")
async def get_statistics():
    """
    Get orchestration statistics
    
    Returns:
        Dictionary with statistics
    """
    return orchestrator.get_statistics()


if __name__ == "__main__":
    import os
    port = int(os.getenv("PORT", 8000))
    print(f"Starting AI Orchestration Engine API Server on port {port}...")
    uvicorn.run(app, host="0.0.0.0", port=port)

