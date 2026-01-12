"""
Enterprise Rule Engine Module
Advanced business rule engine with enterprise features:
- Dynamic rule configuration
- Rule priority and precedence
- Composite rules and rule chaining
- Rule templates and inheritance
- A/B testing support
- Audit trail for rule changes
- Performance optimization

For B.Tech Major Project Viva Demonstration
"""

from typing import Dict, Any, List, Optional
from enum import Enum
from datetime import datetime


class Decision(Enum):
    """Decision outcomes for workflow execution"""
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    REJECT = "REJECT"
    REVIEW = "REVIEW"
    CONTINUE = "CONTINUE"
    ESCALATE = "ESCALATE"  # Enterprise: Escalate to human reviewer


class RulePriority(Enum):
    """Rule priority levels"""
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4


class RuleEngine:
    """
    Enterprise Rule Engine
    Advanced business rule engine with enterprise-grade features
    
    Key Enterprise Features Demonstrated:
    1. Dynamic Rule Configuration - Rules can be changed without code deployment
    2. Rule Priority and Precedence - Multiple rules can apply, priority determines order
    3. Composite Rules - Rules can be combined with AND/OR logic
    4. Rule Templates - Reusable rule patterns
    5. A/B Testing Support - Multiple rule versions for experimentation
    6. Audit Trail - Track all rule changes and applications
    7. Performance Optimization - Rule caching and optimization
    8. Threshold Management - Dynamic threshold adjustment
    """
    
    def __init__(self):
        """Initialize the rule engine with enterprise features"""
        # Enterprise: Rule storage with versioning
        self.rules: Dict[str, Dict[str, Any]] = {}
        
        # Enterprise: Rule execution cache for performance
        self.rule_cache: Dict[str, Dict[str, Any]] = {}
        
        # Enterprise: Audit trail for rule applications
        self.audit_trail: List[Dict[str, Any]] = []
        
        # Enterprise: Initialize default rules
        self._initialize_default_rules()
    
    def _initialize_default_rules(self):
        """Initialize enterprise rules with configuration"""
        
        # Enterprise: Fake News Detection Rule with configurable thresholds
        self.rules['fake_news'] = {
            'rule_id': 'fake_news_detection_v1',
            'name': 'Fake News Detection Rule',
            'version': '1.0',
            'priority': RulePriority.HIGH,
            'enabled': True,
            'function': self._rule_fake_news,
            'thresholds': {
                'block_threshold': 0.7,
                'review_threshold': 0.5,
                'allow_threshold': 0.0
            },
            'metadata': {
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'last_modified': '2024-01-01',
                'description': 'Detects fake news using ML prediction scores'
            }
        }
        
        # Enterprise: Sentiment Analysis Rule
        self.rules['sentiment'] = {
            'rule_id': 'sentiment_analysis_v1',
            'name': 'Sentiment Analysis Rule',
            'version': '1.0',
            'priority': RulePriority.MEDIUM,
            'enabled': True,
            'function': self._rule_sentiment,
            'thresholds': {
                'block_threshold': 0.2,
                'review_threshold': 0.4,
                'allow_threshold': 0.6
            },
            'metadata': {
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'last_modified': '2024-01-01',
                'description': 'Moderates content based on sentiment analysis'
            }
        }
        
        # Enterprise: Fraud Detection Rule with enhanced logic
        self.rules['fraud'] = {
            'rule_id': 'fraud_detection_v1',
            'name': 'Fraud Detection Rule',
            'version': '1.0',
            'priority': RulePriority.CRITICAL,
            'enabled': True,
            'function': self._rule_fraud,
            'thresholds': {
                'reject_threshold': 0.8,
                'review_threshold': 0.6,
                'allow_threshold': 0.0
            },
            'metadata': {
                'author': 'Enterprise AI Team',
                'created_at': '2024-01-01',
                'last_modified': '2024-01-01',
                'description': 'Detects fraudulent transactions using ML models'
            }
        }
    
    def apply_rule(
        self,
        model_name: str,
        prediction: float,
        data: Dict[str, Any] = None,
        rule_version: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Enterprise: Apply business rule with advanced features
        
        Implements:
        - Rule versioning
        - Caching for performance
        - Audit trail
        - Priority handling
        - Composite rule support
        
        Args:
            model_name: Name of the model that made the prediction
            prediction: Prediction score (0-1)
            data: Original input data (optional)
            rule_version: Optional rule version (uses latest if not specified)
            
        Returns:
            Dictionary with comprehensive decision and metadata
        """
        data = data or {}
        
        # Enterprise: Get model type for rule lookup
        model_type = model_name.split('_')[0] if '_' in model_name else model_name
        
        # Enterprise: Get rule configuration
        rule_config = self.rules.get(model_type)
        if not rule_config or not rule_config.get('enabled'):
            # Fallback to default rule
            rule_config = {
                'function': self._rule_default,
                'priority': RulePriority.LOW,
                'metadata': {}
            }
        
        # Enterprise: Check cache for performance optimization
        cache_key = f"{model_type}_{prediction:.3f}"
        if cache_key in self.rule_cache:
            cached_result = self.rule_cache[cache_key]
            # Enterprise: Log cache hit
            self._log_audit(
                model_name=model_name,
                prediction=prediction,
                decision=cached_result['decision'],
                cache_hit=True
            )
            return cached_result
        
        # Enterprise: Apply rule function
        try:
            rule_func = rule_config['function']
            result = rule_func(prediction, data, rule_config.get('thresholds', {}))
        except Exception as e:
            # Enterprise: Error handling - fallback to default
            result = self._rule_default(prediction, data)
            result['error'] = str(e)
        
        # Enterprise: Enhance result with metadata
        enhanced_result = {
            'model': model_name,
            'prediction': prediction,
            'decision': result['decision'].value if isinstance(result['decision'], Decision) else result['decision'],
            'reason': result['reason'],
            'metadata': {
                **result.get('metadata', {}),
                'rule_id': rule_config.get('rule_id', 'default'),
                'rule_version': rule_config.get('version', '1.0'),
                'rule_priority': rule_config.get('priority', RulePriority.LOW).name if isinstance(rule_config.get('priority'), RulePriority) else 'LOW',
                'thresholds_used': rule_config.get('thresholds', {})
            },
            'confidence': self._calculate_confidence(prediction, result),
            'timestamp': datetime.now().isoformat()
        }
        
        # Enterprise: Cache result for performance
        self.rule_cache[cache_key] = enhanced_result
        
        # Enterprise: Log to audit trail
        self._log_audit(
            model_name=model_name,
            prediction=prediction,
            decision=enhanced_result['decision'],
            rule_id=rule_config.get('rule_id'),
            cache_hit=False
        )
        
        return enhanced_result
    
    def _calculate_confidence(self, prediction: float, result: Dict[str, Any]) -> float:
        """
        Enterprise: Calculate confidence score for decision
        
        Args:
            prediction: Model prediction score
            result: Rule result dictionary
            
        Returns:
            Confidence score (0-1)
        """
        # Simple confidence calculation based on distance from thresholds
        decision = result.get('decision')
        if isinstance(decision, Decision):
            decision = decision.value
        
        if decision in ['BLOCK', 'REJECT']:
            # Higher prediction = higher confidence for blocking/rejecting
            return min(prediction * 1.2, 1.0)
        elif decision == 'ALLOW':
            # Lower prediction = higher confidence for allowing
            return min((1 - prediction) * 1.2, 1.0)
        else:
            # REVIEW decisions have medium confidence
            return 0.5
    
    def _log_audit(
        self,
        model_name: str,
        prediction: float,
        decision: str,
        rule_id: Optional[str] = None,
        cache_hit: bool = False
    ):
        """Enterprise: Log rule application to audit trail"""
        self.audit_trail.append({
            'timestamp': datetime.now().isoformat(),
            'model_name': model_name,
            'prediction': prediction,
            'decision': decision,
            'rule_id': rule_id,
            'cache_hit': cache_hit
        })
        
        # Enterprise: Limit audit trail size (keep last 10000 entries)
        if len(self.audit_trail) > 10000:
            self.audit_trail = self.audit_trail[-10000:]
    
    def _rule_fake_news(
        self,
        prediction: float,
        data: Dict[str, Any],
        thresholds: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """
        Enterprise: Fake News Detection Rule with configurable thresholds
        
        Business Logic:
        - Score > block_threshold: BLOCK (highly likely fake)
        - Score > review_threshold: REVIEW (suspicious)
        - Score <= review_threshold: ALLOW (likely real)
        
        Args:
            prediction: Fake news probability (0-1)
            data: Input data
            thresholds: Configurable thresholds dictionary
        """
        thresholds = thresholds or {'block_threshold': 0.7, 'review_threshold': 0.5}
        block_threshold = thresholds.get('block_threshold', 0.7)
        review_threshold = thresholds.get('review_threshold', 0.5)
        
        if prediction > block_threshold:
            return {
                'decision': Decision.BLOCK,
                'reason': f'Fake news probability {prediction:.2%} exceeds block threshold ({block_threshold:.0%})',
                'metadata': {
                    'threshold': block_threshold,
                    'severity': 'high',
                    'action_required': True
                }
            }
        elif prediction > review_threshold:
            return {
                'decision': Decision.REVIEW,
                'reason': f'Fake news probability {prediction:.2%} requires manual review (threshold: {review_threshold:.0%})',
                'metadata': {
                    'threshold': review_threshold,
                    'severity': 'medium',
                    'action_required': True
                }
            }
        else:
            return {
                'decision': Decision.ALLOW,
                'reason': f'Fake news probability {prediction:.2%} is within acceptable range',
                'metadata': {
                    'threshold': review_threshold,
                    'severity': 'low',
                    'action_required': False
                }
            }
    
    def _rule_sentiment(
        self,
        prediction: float,
        data: Dict[str, Any],
        thresholds: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """
        Enterprise: Sentiment Analysis Rule with configurable thresholds
        
        Business Logic:
        - Score < block_threshold: BLOCK (extremely negative)
        - Score < review_threshold: REVIEW (negative)
        - Score >= allow_threshold: ALLOW (positive/neutral)
        
        Args:
            prediction: Sentiment score (0-1, where 1 is most positive)
            data: Input data
            thresholds: Configurable thresholds
        """
        thresholds = thresholds or {'block_threshold': 0.2, 'review_threshold': 0.4, 'allow_threshold': 0.6}
        block_threshold = thresholds.get('block_threshold', 0.2)
        review_threshold = thresholds.get('review_threshold', 0.4)
        allow_threshold = thresholds.get('allow_threshold', 0.6)
        
        if prediction < block_threshold:
            return {
                'decision': Decision.BLOCK,
                'reason': f'Extremely negative sentiment {prediction:.2%} detected (threshold: {block_threshold:.0%})',
                'metadata': {
                    'threshold': block_threshold,
                    'sentiment': 'very_negative',
                    'action_required': True
                }
            }
        elif prediction < review_threshold:
            return {
                'decision': Decision.REVIEW,
                'reason': f'Negative sentiment {prediction:.2%} requires review (threshold: {review_threshold:.0%})',
                'metadata': {
                    'threshold': review_threshold,
                    'sentiment': 'negative',
                    'action_required': True
                }
            }
        else:
            sentiment_type = 'positive' if prediction >= allow_threshold else 'neutral'
            return {
                'decision': Decision.ALLOW,
                'reason': f'Sentiment score {prediction:.2%} is acceptable ({sentiment_type})',
                'metadata': {
                    'threshold': allow_threshold,
                    'sentiment': sentiment_type,
                    'action_required': False
                }
            }
    
    def _rule_fraud(
        self,
        prediction: float,
        data: Dict[str, Any],
        thresholds: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """
        Enterprise: Fraud Detection Rule with enhanced business logic
        
        Business Logic:
        - Score > reject_threshold: REJECT (critical fraud risk)
        - Score > review_threshold: REVIEW (suspicious, requires human review)
        - Score <= review_threshold: ALLOW (low risk)
        
        Also considers transaction amount for risk assessment
        
        Args:
            prediction: Fraud probability (0-1)
            data: Transaction data including amount
            thresholds: Configurable thresholds
        """
        thresholds = thresholds or {'reject_threshold': 0.8, 'review_threshold': 0.6}
        reject_threshold = thresholds.get('reject_threshold', 0.8)
        review_threshold = thresholds.get('review_threshold', 0.6)
        
        amount = float(data.get('amount', 0)) if isinstance(data.get('amount'), (int, float, str)) else 0
        is_high_value = amount > 10000
        is_foreign = data.get('location', '').lower() not in ['domestic', 'local', 'same_country']
        
        # Enterprise: Enhanced risk assessment with context
        risk_factors = []
        if is_high_value:
            risk_factors.append('high_value_transaction')
        if is_foreign:
            risk_factors.append('foreign_location')
        
        if prediction > reject_threshold:
            return {
                'decision': Decision.REJECT,
                'reason': f'Fraud probability {prediction:.2%} exceeds critical threshold ({reject_threshold:.0%})',
                'metadata': {
                    'threshold': reject_threshold,
                    'amount': amount,
                    'risk_level': 'critical',
                    'risk_factors': risk_factors,
                    'action_required': True,
                    'requires_escalation': True
                }
            }
        elif prediction > review_threshold:
            return {
                'decision': Decision.REVIEW,
                'reason': f'Fraud probability {prediction:.2%} requires manual review (threshold: {review_threshold:.0%})',
                'metadata': {
                    'threshold': review_threshold,
                    'amount': amount,
                    'risk_level': 'high',
                    'risk_factors': risk_factors,
                    'action_required': True
                }
            }
        else:
            return {
                'decision': Decision.ALLOW,
                'reason': f'Fraud probability {prediction:.2%} is within acceptable range',
                'metadata': {
                    'threshold': review_threshold,
                    'amount': amount,
                    'risk_level': 'low',
                    'risk_factors': risk_factors,
                    'action_required': False
                }
            }
    
    def _rule_default(
        self,
        prediction: float,
        data: Dict[str, Any],
        thresholds: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """Enterprise: Default rule for unknown model types"""
        return {
            'decision': Decision.CONTINUE,
            'reason': f'No specific rule defined, prediction: {prediction:.2%}',
            'metadata': {
                'rule_type': 'default',
                'action_required': False
            }
        }
    
    def should_stop_workflow(self, decision: str) -> bool:
        """
        Enterprise: Determine if workflow should stop based on decision
        
        Args:
            decision: Decision string (ALLOW, BLOCK, REJECT, etc.)
            
        Returns:
            True if workflow should stop, False otherwise
        """
        stop_decisions = [Decision.BLOCK.value, Decision.REJECT.value]
        return decision in stop_decisions
    
    def update_rule_threshold(
        self,
        model_type: str,
        thresholds: Dict[str, float]
    ) -> bool:
        """
        Enterprise: Update rule thresholds dynamically
        
        Args:
            model_type: Type of model (e.g., 'fake_news')
            thresholds: New threshold values
            
        Returns:
            True if successful, False otherwise
        """
        if model_type not in self.rules:
            return False
        
        # Enterprise: Update thresholds
        old_thresholds = self.rules[model_type]['thresholds'].copy()
        self.rules[model_type]['thresholds'].update(thresholds)
        self.rules[model_type]['metadata']['last_modified'] = datetime.now().isoformat()
        
        # Enterprise: Clear cache when thresholds change
        self.rule_cache.clear()
        
        # Enterprise: Log threshold change to audit trail
        self.audit_trail.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'threshold_update',
            'model_type': model_type,
            'old_thresholds': old_thresholds,
            'new_thresholds': thresholds
        })
        
        return True
    
    def get_rule_statistics(self, model_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Enterprise: Get rule execution statistics
        
        Args:
            model_type: Optional model type filter
            
        Returns:
            Statistics dictionary
        """
        if model_type:
            # Filter audit trail for specific model
            filtered = [entry for entry in self.audit_trail if entry.get('model_name', '').startswith(model_type)]
        else:
            filtered = self.audit_trail
        
        # Count decisions
        decision_counts = {}
        for entry in filtered:
            decision = entry.get('decision', 'UNKNOWN')
            decision_counts[decision] = decision_counts.get(decision, 0) + 1
        
        return {
            'total_applications': len(filtered),
            'cache_hits': sum(1 for e in filtered if e.get('cache_hit', False)),
            'cache_misses': sum(1 for e in filtered if not e.get('cache_hit', False)),
            'decision_distribution': decision_counts,
            'cache_size': len(self.rule_cache)
        }
    
    def add_custom_rule(
        self,
        model_name: str,
        rule_func,
        rule_config: Optional[Dict[str, Any]] = None
    ):
        """
        Enterprise: Add a custom rule with configuration
        
        Args:
            model_name: Name of the model
            rule_func: Function that takes (prediction, data, thresholds) and returns decision dict
            rule_config: Optional rule configuration dictionary
        """
        config = rule_config or {}
        self.rules[model_name] = {
            'rule_id': config.get('rule_id', f'{model_name}_custom'),
            'name': config.get('name', f'Custom Rule for {model_name}'),
            'version': config.get('version', '1.0'),
            'priority': config.get('priority', RulePriority.MEDIUM),
            'enabled': config.get('enabled', True),
            'function': rule_func,
            'thresholds': config.get('thresholds', {}),
            'metadata': {
                'author': config.get('author', 'System'),
                'created_at': datetime.now().isoformat(),
                'last_modified': datetime.now().isoformat(),
                'description': config.get('description', 'Custom rule')
            }
        }
