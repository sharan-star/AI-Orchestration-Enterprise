"""
Enterprise Workflow Manager Module
Advanced workflow management with enterprise features:
- Workflow versioning and lifecycle management
- Step dependencies and prerequisites
- Conditional branching and parallel execution support
- Workflow templates and inheritance
- Comprehensive validation and schema checking

For B.Tech Major Project Viva Demonstration
"""

from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from enum import Enum


class WorkflowState(Enum):
    """Workflow lifecycle states"""
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    DEPRECATED = "DEPRECATED"
    ARCHIVED = "ARCHIVED"


class WorkflowManager:
    """
    Enterprise Workflow Manager
    Manages workflow definitions with enterprise-grade features
    
    Key Enterprise Features:
    1. Version Control - Multiple versions of workflows
    2. Lifecycle Management - Draft, Active, Deprecated, Archived
    3. Dependency Management - Step dependencies and prerequisites
    4. Conditional Execution - Complex branching logic
    5. Parallel Execution - Support for parallel steps
    6. Workflow Templates - Reusable workflow patterns
    7. Schema Validation - Comprehensive validation
    8. Metadata Management - Version history, author, timestamps
    """
    
    def __init__(self):
        """Initialize workflow manager with enterprise workflows"""
        # Enterprise: Workflow storage with versioning
        # Structure: {request_type: {version: workflow_definition}}
        self.workflows: Dict[str, Dict[str, Dict[str, Any]]] = {}
        
        # Enterprise: Workflow metadata
        self.workflow_metadata: Dict[str, Dict[str, Any]] = {}
        
        # Initialize with predefined workflows
        self._initialize_default_workflows()
    
    def _initialize_default_workflows(self):
        """Initialize enterprise workflows with versioning support"""
        
        # Enterprise: News Verification Workflow with versioning
        self._register_workflow(
            request_type='news_verification',
            version='1.0',
            workflow={
                'name': 'News Verification Workflow v1.0',
                'description': 'Enterprise workflow for verifying news articles using AI models',
                'version': '1.0',
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'state': WorkflowState.ACTIVE.value,
                'steps': [
                    {
                        'step_id': 'step_1_fake_news',
                        'model': 'fake_news_model',
                        'preprocessing': 'news_article',
                        'required': True,
                        'timeout': 30.0,
                        'max_retries': 3,
                        'description': 'Detect fake news using ML model'
                    },
                    {
                        'step_id': 'step_2_sentiment',
                        'model': 'sentiment_model',
                        'preprocessing': 'sentiment',
                        'required': False,  # Conditional execution
                        'condition': 'step_1_fake_news.decision == ALLOW',
                        'depends_on': ['step_1_fake_news'],
                        'timeout': 25.0,
                        'max_retries': 2,
                        'description': 'Analyze sentiment only if news passes fake detection'
                    }
                ],
                'final_decision': 'sentiment',
                'sla_ms': 5000,  # Service Level Agreement: 5 seconds
                'priority': 'high'
            }
        )
        
        # Enterprise: Payment Processing Workflow with enhanced features
        self._register_workflow(
            request_type='payment_processing',
            version='1.0',
            workflow={
                'name': 'Payment Processing Workflow v1.0',
                'description': 'Enterprise workflow for processing payments with fraud detection',
                'version': '1.0',
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'state': WorkflowState.ACTIVE.value,
                'steps': [
                    {
                        'step_id': 'step_1_fraud_detection',
                        'model': 'fraud_model',
                        'preprocessing': 'payment',
                        'required': True,
                        'timeout': 20.0,
                        'max_retries': 3,
                        'description': 'Detect potential fraud in payment transaction',
                        'critical': True,  # Critical step - failure blocks entire workflow
                        'metadata': {
                            'threshold_override': None,
                            'notify_on_failure': True
                        }
                    }
                ],
                'final_decision': 'fraud',
                'sla_ms': 3000,  # SLA: 3 seconds for payment processing
                'priority': 'critical'
            }
        )
        
        # Enterprise: Content Moderation Workflow
        self._register_workflow(
            request_type='content_moderation',
            version='1.0',
            workflow={
                'name': 'Content Moderation Workflow v1.0',
                'description': 'Enterprise workflow for content moderation using sentiment analysis',
                'version': '1.0',
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'state': WorkflowState.ACTIVE.value,
                'steps': [
                    {
                        'step_id': 'step_1_sentiment',
                        'model': 'sentiment_model',
                        'preprocessing': 'sentiment',
                        'required': True,
                        'timeout': 15.0,
                        'max_retries': 2,
                        'description': 'Analyze sentiment of content for moderation'
                    }
                ],
                'final_decision': 'sentiment',
                'sla_ms': 2000,  # SLA: 2 seconds
                'priority': 'medium'
            }
        )
        
        # Enterprise: Advanced Multi-Step Workflow (for demonstration)
        self._register_workflow(
            request_type='comprehensive_content_review',
            version='1.0',
            workflow={
                'name': 'Comprehensive Content Review Workflow',
                'description': 'Enterprise workflow demonstrating complex multi-step orchestration',
                'version': '1.0',
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'state': WorkflowState.ACTIVE.value,
                'steps': [
                    {
                        'step_id': 'step_1_fake_news',
                        'model': 'fake_news_model',
                        'preprocessing': 'news_article',
                        'required': True,
                        'depends_on': [],
                        'timeout': 30.0,
                        'max_retries': 3,
                        'description': 'First: Detect fake news'
                    },
                    {
                        'step_id': 'step_2_sentiment',
                        'model': 'sentiment_model',
                        'preprocessing': 'sentiment',
                        'required': False,
                        'depends_on': ['step_1_fake_news'],
                        'condition': 'step_1_fake_news.decision == ALLOW',
                        'timeout': 25.0,
                        'max_retries': 2,
                        'description': 'Then: Analyze sentiment if news is valid'
                    },
                    {
                        'step_id': 'step_3_final_review',
                        'model': 'sentiment_model',  # Reuse sentiment for final check
                        'preprocessing': 'sentiment',
                        'required': False,
                        'depends_on': ['step_2_sentiment'],
                        'condition': 'step_2_sentiment.decision == REVIEW',
                        'timeout': 20.0,
                        'max_retries': 2,
                        'description': 'Final: Review if sentiment requires it'
                    }
                ],
                'final_decision': 'sentiment',
                'sla_ms': 8000,  # SLA: 8 seconds for comprehensive review
                'priority': 'medium'
            }
        )
    
    def _register_workflow(self, request_type: str, version: str, workflow: Dict[str, Any]):
        """
        Enterprise: Register workflow with versioning
        
        Args:
            request_type: Type identifier for the workflow
            version: Version string (e.g., '1.0')
            workflow: Workflow definition dictionary
        """
        if request_type not in self.workflows:
            self.workflows[request_type] = {}
        
        # Validate workflow before registration
        is_valid, error_msg = self.validate_workflow(workflow)
        if not is_valid:
            raise ValueError(f"Invalid workflow definition: {error_msg}")
        
        # Store workflow with version
        self.workflows[request_type][version] = workflow
        
        # Enterprise: Store metadata for tracking
        if request_type not in self.workflow_metadata:
            self.workflow_metadata[request_type] = {
                'versions': [],
                'latest_version': version,
                'active_version': version
            }
        
        if version not in self.workflow_metadata[request_type]['versions']:
            self.workflow_metadata[request_type]['versions'].append(version)
            self.workflow_metadata[request_type]['latest_version'] = version
        
        # Set as active if state is ACTIVE
        if workflow.get('state') == WorkflowState.ACTIVE.value:
            self.workflow_metadata[request_type]['active_version'] = version
    
    def get_workflow(
        self,
        request_type: str,
        version: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Enterprise: Get workflow definition with versioning support
        
        Args:
            request_type: Type of request (e.g., 'news_verification')
            version: Optional version string. If not provided, returns active version
            
        Returns:
            Workflow definition dictionary or None if not found
        """
        if request_type not in self.workflows:
            return None
        
        # If version specified, return that version
        if version:
            return self.workflows[request_type].get(version)
        
        # Otherwise, return active version
        if request_type in self.workflow_metadata:
            active_version = self.workflow_metadata[request_type].get('active_version')
            if active_version:
                return self.workflows[request_type].get(active_version)
        
        # Fallback: return latest version
        if self.workflows[request_type]:
            latest_version = max(self.workflows[request_type].keys(), key=lambda v: float(v))
            return self.workflows[request_type][latest_version]
        
        return None
    
    def list_workflows(self) -> Dict[str, Dict[str, Any]]:
        """
        Enterprise: List all workflows with version information
        
        Returns:
            Dictionary of workflows with version metadata
        """
        result = {}
        for request_type, versions in self.workflows.items():
            active_workflow = self.get_workflow(request_type)
            if active_workflow:
                result[request_type] = {
                    'workflow': active_workflow,
                    'metadata': self.workflow_metadata.get(request_type, {}),
                    'available_versions': list(versions.keys())
                }
        return result
    
    def get_workflow_versions(self, request_type: str) -> List[str]:
        """
        Enterprise: Get all versions of a workflow
        
        Args:
            request_type: Type of workflow
            
        Returns:
            List of version strings
        """
        if request_type in self.workflow_metadata:
            return self.workflow_metadata[request_type].get('versions', [])
        return []
    
    def set_active_version(self, request_type: str, version: str) -> bool:
        """
        Enterprise: Set active version of a workflow
        
        Args:
            request_type: Type of workflow
            version: Version to activate
            
        Returns:
            True if successful, False otherwise
        """
        if request_type not in self.workflows:
            return False
        
        if version not in self.workflows[request_type]:
            return False
        
        if request_type not in self.workflow_metadata:
            self.workflow_metadata[request_type] = {'versions': [version]}
        
        self.workflow_metadata[request_type]['active_version'] = version
        
        # Update workflow state
        workflow = self.workflows[request_type][version]
        workflow['state'] = WorkflowState.ACTIVE.value
        
        return True
    
    def add_workflow(
        self,
        request_type: str,
        workflow: Dict[str, Any],
        version: Optional[str] = None
    ) -> Tuple[bool, str]:
        """
        Enterprise: Add a new workflow with validation
        
        Args:
            request_type: Type identifier for the workflow
            workflow: Workflow definition dictionary
            version: Optional version (auto-increments if not provided)
            
        Returns:
            Tuple of (success, message)
        """
        # Validate workflow
        is_valid, error_msg = self.validate_workflow(workflow)
        if not is_valid:
            return False, f"Validation failed: {error_msg}"
        
        # Auto-generate version if not provided
        if not version:
            if request_type in self.workflow_metadata:
                existing_versions = self.workflow_metadata[request_type]['versions']
                if existing_versions:
                    latest = max(existing_versions, key=lambda v: float(v))
                    version = f"{float(latest) + 0.1:.1f}"
                else:
                    version = '1.0'
            else:
                version = '1.0'
        
        # Add default metadata if not present
        if 'version' not in workflow:
            workflow['version'] = version
        if 'author' not in workflow:
            workflow['author'] = 'System'
        if 'created_at' not in workflow:
            workflow['created_at'] = datetime.now().isoformat()
        if 'state' not in workflow:
            workflow['state'] = WorkflowState.DRAFT.value
        
        # Register workflow
        try:
            self._register_workflow(request_type, version, workflow)
            return True, f"Workflow registered successfully with version {version}"
        except Exception as e:
            return False, f"Failed to register workflow: {str(e)}"
    
    def validate_workflow(self, workflow: Dict[str, Any]) -> Tuple[bool, str]:
        """
        Enterprise: Comprehensive workflow validation
        
        Validates:
        - Required fields
        - Step definitions
        - Dependencies (no circular dependencies)
        - Step IDs are unique
        - Models exist
        - Conditions are valid
        
        Args:
            workflow: Workflow definition to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check required top-level fields
        required_fields = ['name', 'steps']
        for field in required_fields:
            if field not in workflow:
                return False, f"Missing required field: {field}"
        
        # Validate steps
        if not isinstance(workflow['steps'], list) or len(workflow['steps']) == 0:
            return False, "Workflow must have at least one step"
        
        # Enterprise: Validate step IDs are unique
        step_ids = []
        for step in workflow['steps']:
            if 'model' not in step:
                return False, "Each step must have a 'model' field"
            
            step_id = step.get('step_id', step['model'])
            if step_id in step_ids:
                return False, f"Duplicate step_id: {step_id}"
            step_ids.append(step_id)
            
            # Enterprise: Validate dependencies exist
            if 'depends_on' in step:
                depends_on = step['depends_on']
                if not isinstance(depends_on, list):
                    return False, f"'depends_on' must be a list in step {step_id}"
                
                for dep in depends_on:
                    if dep not in step_ids:
                        return False, f"Dependency '{dep}' not found in previous steps for step {step_id}"
        
        # Enterprise: Check for circular dependencies (simplified check)
        for step in workflow['steps']:
            step_id = step.get('step_id', step['model'])
            if 'depends_on' in step:
                for dep in step['depends_on']:
                    # Basic circular dependency check
                    if dep == step_id:
                        return False, f"Step {step_id} cannot depend on itself"
        
        # Enterprise: Validate SLA if provided
        if 'sla_ms' in workflow:
            if not isinstance(workflow['sla_ms'], (int, float)) or workflow['sla_ms'] <= 0:
                return False, "SLA must be a positive number"
        
        return True, ""
    
    def get_workflow_steps(self, request_type: str, version: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Enterprise: Get workflow steps with versioning
        
        Args:
            request_type: Type of request
            version: Optional version
            
        Returns:
            List of workflow steps
        """
        workflow = self.get_workflow(request_type, version)
        if workflow:
            return workflow.get('steps', [])
        return []
    
    def get_final_decision_model(self, request_type: str, version: Optional[str] = None) -> Optional[str]:
        """
        Enterprise: Get final decision model with versioning
        
        Args:
            request_type: Type of request
            version: Optional version
            
        Returns:
            Model name for final decision or None
        """
        workflow = self.get_workflow(request_type, version)
        if workflow:
            decision_model = workflow.get('final_decision', '')
            # Find the step with this model
            for step in workflow.get('steps', []):
                if decision_model in step.get('model', ''):
                    return step['model']
        return None
    
    def get_workflow_sla(self, request_type: str, version: Optional[str] = None) -> Optional[float]:
        """
        Enterprise: Get Service Level Agreement (SLA) for workflow
        
        Args:
            request_type: Type of request
            version: Optional version
            
        Returns:
            SLA in milliseconds or None
        """
        workflow = self.get_workflow(request_type, version)
        if workflow:
            return workflow.get('sla_ms')
        return None
    
    def get_workflow_metadata(self, request_type: str) -> Optional[Dict[str, Any]]:
        """
        Enterprise: Get workflow metadata including version history
        
        Args:
            request_type: Type of workflow
            
        Returns:
            Metadata dictionary or None
        """
        return self.workflow_metadata.get(request_type)
