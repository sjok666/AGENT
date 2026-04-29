"""Unit tests for data models."""

import pytest
from datetime import datetime
from pydantic import ValidationError

from src.models import (
    AgentType,
    WorkflowState,
    WorkflowStage,
    MessageType,
    CreationRequirements,
    Section,
    ContentOutline,
    DraftSection,
    ContentDraft,
    QualityScores,
    ImprovementSuggestion,
    ReviewReport,
    WorkflowContext,
    VersionReference,
    WorkflowStateRecord,
    AgentMessage,
)


class TestEnums:
    """Test enum types."""

    def test_agent_type_values(self):
        """Test AgentType enum has correct values."""
        assert AgentType.PLANNING == "planning"
        assert AgentType.WRITING == "writing"
        assert AgentType.REVIEW == "review"
        assert AgentType.OPTIMIZATION == "optimization"

    def test_workflow_state_values(self):
        """Test WorkflowState enum has correct values."""
        assert WorkflowState.CREATED == "created"
        assert WorkflowState.PLANNING == "planning"
        assert WorkflowState.COMPLETED == "completed"
        assert WorkflowState.FAILED == "failed"

    def test_message_type_values(self):
        """Test MessageType enum has correct values."""
        assert MessageType.OUTLINE_REQUEST == "outline_request"
        assert MessageType.DRAFT_REQUEST == "draft_request"
        assert MessageType.ERROR == "error"


class TestCreationRequirements:
    """Test CreationRequirements model."""

    def test_creation_requirements_minimal(self):
        """Test creating requirements with no optional fields."""
        req = CreationRequirements()
        assert req.target_audience is None
        assert req.content_length is None
        assert req.style_preference is None
        assert req.tone is None
        assert req.keywords is None

    def test_creation_requirements_full(self):
        """Test creating requirements with all fields."""
        req = CreationRequirements(
            target_audience="developers",
            content_length=1000,
            style_preference="technical",
            tone="formal",
            keywords=["python", "testing"],
        )
        assert req.target_audience == "developers"
        assert req.content_length == 1000
        assert req.tone == "formal"
        assert len(req.keywords) == 2

    def test_creation_requirements_invalid_length(self):
        """Test that negative content length is rejected."""
        with pytest.raises(ValidationError):
            CreationRequirements(content_length=-100)


class TestContentOutline:
    """Test ContentOutline model."""

    def test_content_outline_valid(self):
        """Test creating a valid content outline."""
        sections = [
            Section(title="Introduction", key_points=["point1"], order=0),
            Section(title="Body", key_points=["point2"], order=1),
            Section(title="Conclusion", key_points=["point3"], order=2),
        ]
        outline = ContentOutline(sections=sections)
        assert len(outline.sections) == 3
        assert outline.sections[0].title == "Introduction"

    def test_content_outline_minimum_sections(self):
        """Test that outline requires at least 3 sections."""
        sections = [
            Section(title="Introduction", key_points=["point1"], order=0),
            Section(title="Body", key_points=["point2"], order=1),
        ]
        with pytest.raises(ValidationError):
            ContentOutline(sections=sections)

    def test_content_outline_duplicate_orders(self):
        """Test that duplicate section orders are rejected."""
        sections = [
            Section(title="Section 1", key_points=["point1"], order=0),
            Section(title="Section 2", key_points=["point2"], order=0),
            Section(title="Section 3", key_points=["point3"], order=1),
        ]
        with pytest.raises(ValidationError):
            ContentOutline(sections=sections)


class TestContentDraft:
    """Test ContentDraft model."""

    def test_content_draft_valid(self):
        """Test creating a valid content draft."""
        sections = [
            DraftSection(title="Intro", content="Introduction text", word_count=10)
        ]
        draft = ContentDraft(
            content="Full content text " * 50,  # Make it > 500 chars
            sections=sections,
            version=1,
        )
        assert draft.version == 1
        assert len(draft.sections) == 1
        assert draft.created_at is not None

    def test_content_draft_minimum_length(self):
        """Test that draft requires minimum 500 characters."""
        sections = [DraftSection(title="Intro", content="Short", word_count=1)]
        with pytest.raises(ValidationError):
            ContentDraft(content="Too short", sections=sections, version=1)


class TestQualityScores:
    """Test QualityScores model."""

    def test_quality_scores_valid(self):
        """Test creating valid quality scores."""
        scores = QualityScores(
            factual_accuracy=85.0,
            logical_coherence=90.0,
            language_fluency=88.0,
            overall=87.7,
        )
        assert scores.factual_accuracy == 85.0
        assert scores.overall == 87.7

    def test_quality_scores_out_of_range(self):
        """Test that scores must be between 0 and 100."""
        with pytest.raises(ValidationError):
            QualityScores(
                factual_accuracy=150.0,
                logical_coherence=90.0,
                language_fluency=88.0,
                overall=87.7,
            )


class TestReviewReport:
    """Test ReviewReport model."""

    def test_review_report_valid(self):
        """Test creating a valid review report."""
        scores = QualityScores(
            factual_accuracy=85.0,
            logical_coherence=90.0,
            language_fluency=88.0,
            overall=87.7,
        )
        report = ReviewReport(
            scores=scores,
            passed=True,
            suggestions=[],
            strengths=["Clear writing"],
            weaknesses=[],
        )
        assert report.passed is True
        assert report.scores.overall == 87.7


class TestWorkflowContext:
    """Test WorkflowContext model."""

    def test_workflow_context_valid(self):
        """Test creating a valid workflow context."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="Test topic for content creation",
            requirements=CreationRequirements(),
        )
        assert context.workflow_id == "wf-123"
        assert context.quality_threshold == 70.0
        assert context.iteration_limit == 5
        assert context.current_iteration == 0

    def test_workflow_context_topic_minimum_length(self):
        """Test that topic requires at least 10 characters."""
        with pytest.raises(ValidationError):
            WorkflowContext(
                workflow_id="wf-123",
                topic="Short",
                requirements=CreationRequirements(),
            )


class TestAgentMessage:
    """Test AgentMessage model."""

    def test_agent_message_valid(self):
        """Test creating a valid agent message."""
        message = AgentMessage(
            message_id="msg-123",
            workflow_id="wf-123",
            sender=AgentType.PLANNING,
            receiver=AgentType.WRITING,
            message_type=MessageType.OUTLINE_RESPONSE,
            payload={"outline": "test"},
        )
        assert message.message_id == "msg-123"
        assert message.sender == AgentType.PLANNING
        assert message.retry_count == 0

    def test_agent_message_system_sender(self):
        """Test that message can have 'system' as sender."""
        message = AgentMessage(
            message_id="msg-123",
            workflow_id="wf-123",
            sender="system",
            receiver=AgentType.PLANNING,
            message_type=MessageType.OUTLINE_REQUEST,
            payload={},
        )
        assert message.sender == "system"


class TestWorkflowStateRecord:
    """Test WorkflowStateRecord model."""

    def test_workflow_state_record_valid(self):
        """Test creating a valid workflow state record."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="Test topic for content creation",
            requirements=CreationRequirements(),
        )
        record = WorkflowStateRecord(
            workflow_id="wf-123",
            state=WorkflowState.CREATED,
            stage=WorkflowStage.PLANNING,
            context=context,
        )
        assert record.workflow_id == "wf-123"
        assert record.state == WorkflowState.CREATED
        assert record.outline is None
        assert len(record.versions) == 0
