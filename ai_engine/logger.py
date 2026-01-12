"""
Logger Module
Handles logging of orchestration decisions and workflow executions
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, List
from pathlib import Path


class OrchestrationLogger:
    """
    Enterprise Orchestration Logger
    Logs all workflow executions, decisions, and model predictions
    """
    
    def __init__(self, log_file: str = "../database/workflow_logs.json"):
        """
        Initialize the logger
        
        Args:
            log_file: Path to the JSON log file
        """
        self.log_file = Path(__file__).parent.parent / "database" / "workflow_logs.json"
        self.logs: List[Dict[str, Any]] = []
        self._load_logs()
    
    def _load_logs(self):
        """Load existing logs from file"""
        try:
            if self.log_file.exists():
                with open(self.log_file, 'r', encoding='utf-8') as f:
                    self.logs = json.load(f)
            else:
                self.logs = []
        except Exception as e:
            print(f"Warning: Could not load logs: {e}")
            self.logs = []
    
    def _save_logs(self):
        """Save logs to file"""
        try:
            # Ensure directory exists
            self.log_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.log_file, 'w', encoding='utf-8') as f:
                json.dump(self.logs, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving logs: {e}")
    
    def log_workflow_execution(
        self,
        request_id: str,
        request_type: str,
        input_data: Dict[str, Any],
        workflow_results: List[Dict[str, Any]],
        final_decision: str,
        execution_time: float
    ):
        """
        Log a complete workflow execution
        
        Args:
            request_id: Unique request identifier
            request_type: Type of request/workflow
            input_data: Original input data
            workflow_results: List of model predictions and decisions
            final_decision: Final decision (ALLOW, BLOCK, REJECT, etc.)
            execution_time: Time taken in seconds
        """
        log_entry = {
            'request_id': request_id,
            'timestamp': datetime.now().isoformat(),
            'request_type': request_type,
            'input_data': input_data,
            'workflow_results': workflow_results,
            'final_decision': final_decision,
            'execution_time_ms': round(execution_time * 1000, 2),
            'status': 'completed'
        }
        
        self.logs.append(log_entry)
        self._save_logs()
        
        return log_entry
    
    def log_model_prediction(
        self,
        request_id: str,
        model_name: str,
        prediction: float,
        decision: Dict[str, Any],
        preprocessing_data: Any = None
    ):
        """
        Log a single model prediction
        
        Args:
            request_id: Request identifier
            model_name: Name of the model
            prediction: Prediction score
            decision: Decision dictionary from rule engine
            preprocessing_data: Preprocessed data used
        """
        log_entry = {
            'request_id': request_id,
            'timestamp': datetime.now().isoformat(),
            'model': model_name,
            'prediction': prediction,
            'decision': decision,
            'preprocessing_data': str(preprocessing_data)[:200] if preprocessing_data else None
        }
        
        return log_entry
    
    def get_logs(
        self,
        request_type: str = None,
        limit: int = 100,
        start_date: str = None,
        end_date: str = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve logs with optional filtering
        
        Args:
            request_type: Filter by request type
            limit: Maximum number of logs to return
            start_date: Start date filter (ISO format)
            end_date: End date filter (ISO format)
            
        Returns:
            List of log entries
        """
        filtered_logs = self.logs.copy()
        
        # Filter by request type
        if request_type:
            filtered_logs = [log for log in filtered_logs if log.get('request_type') == request_type]
        
        # Filter by date range
        if start_date:
            filtered_logs = [
                log for log in filtered_logs
                if log.get('timestamp', '') >= start_date
            ]
        
        if end_date:
            filtered_logs = [
                log for log in filtered_logs
                if log.get('timestamp', '') <= end_date
            ]
        
        # Sort by timestamp (newest first) and limit
        filtered_logs.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        
        return filtered_logs[:limit]
    
    def get_log_by_request_id(self, request_id: str) -> Dict[str, Any]:
        """
        Get a specific log entry by request ID
        
        Args:
            request_id: Request identifier
            
        Returns:
            Log entry or empty dict if not found
        """
        for log in reversed(self.logs):  # Search from newest
            if log.get('request_id') == request_id:
                return log
        return {}
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about logged workflows
        
        Returns:
            Dictionary with statistics
        """
        if not self.logs:
            return {
                'total_executions': 0,
                'by_request_type': {},
                'by_decision': {},
                'average_execution_time_ms': 0
            }
        
        stats = {
            'total_executions': len(self.logs),
            'by_request_type': {},
            'by_decision': {},
            'execution_times': []
        }
        
        for log in self.logs:
            # Count by request type
            req_type = log.get('request_type', 'unknown')
            stats['by_request_type'][req_type] = stats['by_request_type'].get(req_type, 0) + 1
            
            # Count by decision
            decision = log.get('final_decision', 'unknown')
            stats['by_decision'][decision] = stats['by_decision'].get(decision, 0) + 1
            
            # Collect execution times
            exec_time = log.get('execution_time_ms', 0)
            if exec_time > 0:
                stats['execution_times'].append(exec_time)
        
        # Calculate average execution time
        if stats['execution_times']:
            stats['average_execution_time_ms'] = sum(stats['execution_times']) / len(stats['execution_times'])
        else:
            stats['average_execution_time_ms'] = 0
        
        del stats['execution_times']  # Remove temporary list
        
        return stats


# Global logger instance
orchestration_logger = OrchestrationLogger()

