"""Enumeration types for the multi-agent content creation platform."""

from enum import Enum


class AgentType(str, Enum):
    """Types of agents in the system."""
    
    PLANNING = "planning"
    WRITING = "writing"
    REVIEW = "review"
    OPTIMIZATION = "optimization"


class WorkflowState(str, Enum):
    """States of a content creation workflow."""
    
    CREATED = "created"
    PLANNING = "planning"
    WRITING = "writing"
    REVIEWING = "reviewing"
    OPTIMIZING = "optimizing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    ITERATION_LIMIT_REACHED = "iteration_limit_reached"


class WorkflowStage(str, Enum):
    """Stages of workflow execution."""
    
    PLANNING = "planning"
    WRITING = "writing"
    REVIEW = "review"
    OPTIMIZATION = "optimization"
    FINALIZATION = "finalization"


class MessageType(str, Enum):
    """Types of messages exchanged between agents."""
    
    OUTLINE_REQUEST = "outline_request"
    OUTLINE_RESPONSE = "outline_response"
    DRAFT_REQUEST = "draft_request"
    DRAFT_RESPONSE = "draft_response"
    REVIEW_REQUEST = "review_request"
    REVIEW_RESPONSE = "review_response"
    OPTIMIZATION_REQUEST = "optimization_request"
    OPTIMIZATION_RESPONSE = "optimization_response"
    ERROR = "error"
