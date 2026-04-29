"""Comprehensive validation tests for data models."""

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


class TestModelValidation:
    """Test comprehensive model validation."""

    def test_all_enums_are_strings(self):
        """Test that all enums inherit from str."""
        assert isinstance(AgentType.PLANNING, str)
        assert isinstance(WorkflowState.CREATED, str)
        assert isinstance(WorkflowStage.PLANNING, str)
        assert isinstance(MessageType.OUTLINE_REQUEST, str)

    def test_section_validation(self):
        """Test Section model validation."""
        # Valid section
        section = Section(
            title="Test Section",
            key_points=["point1", "point2"],
            order=0,
            estimated_words=100,
        )
        assert section.title == "Test Section"
        assert len(section.key_points) == 2

        # Empty title should fail
        with pytest.raises(ValidationError):
            Section(title="", key_points=["point1"], order=0)

        # Negative order should fail
        with pytest.raises(ValidationError):
            Section(title="Test", key_points=["point1"], order=-1)

    def test_improvement_suggestion_validation(self):
        """Test ImprovementSuggestion model validation."""
        # Valid suggestion
        suggestion = ImprovementSuggestion(
            dimension="accuracy",
            severity="major",
            description="Needs fact checking",
            location="Section 2",
            suggested_fix="Add citation",
        )
        assert suggestion.dimension == "accuracy"
        assert suggestion.severity == "major"

        # Invalid dimension should fail
        with pytest.raises(ValidationError):
            ImprovementSuggestion(
                dimension="invalid",
                severity="major",
                description="Test",
            )

        # Invalid severity should fail
        with pytest.raises(ValidationError):
            ImprovementSuggestion(
                dimension="accuracy",
                severity="invalid",
                description="Test",
            )

    def test_version_reference_validation(self):
        """Test VersionReference model validation."""
        # Valid version reference
        version = VersionReference(
            version_number=1,
            draft_id="draft-123",
            review_id="review-123",
        )
        assert version.version_number == 1
        assert version.draft_id == "draft-123"

        # Version number must be >= 1
        with pytest.raises(ValidationError):
            VersionReference(version_number=0, draft_id="draft-123")

    def test_workflow_context_defaults(self):
        """Test WorkflowContext default values."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="This is a test topic for content",
            requirements=CreationRequirements(),
        )
        assert context.quality_threshold == 70.0
        assert context.iteration_limit == 5
        assert context.current_iteration == 0
        assert context.template is None

    def test_workflow_context_custom_values(self):
        """Test WorkflowContext with custom values."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="This is a test topic for content",
            requirements=CreationRequirements(),
            quality_threshold=85.0,
            iteration_limit=10,
            current_iteration=3,
        )
        assert context.quality_threshold == 85.0
        assert context.iteration_limit == 10
        assert context.current_iteration == 3

    def test_workflow_state_record_timestamps(self):
        """Test WorkflowStateRecord timestamp handling."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="This is a test topic for content",
            requirements=CreationRequirements(),
        )
        record = WorkflowStateRecord(
            workflow_id="wf-123",
            state=WorkflowState.CREATED,
            stage=WorkflowStage.PLANNING,
            context=context,
        )
        assert isinstance(record.created_at, datetime)
        assert isinstance(record.updated_at, datetime)
        assert record.completed_at is None

    def test_agent_message_retry_count(self):
        """Test AgentMessage retry count validation."""
        message = AgentMessage(
            message_id="msg-123",
            workflow_id="wf-123",
            sender=AgentType.PLANNING,
            receiver=AgentType.WRITING,
            message_type=MessageType.OUTLINE_RESPONSE,
            payload={},
        )
        assert message.retry_count == 0

        # Negative retry count should fail
        with pytest.raises(ValidationError):
            AgentMessage(
                message_id="msg-123",
                workflow_id="wf-123",
                sender=AgentType.PLANNING,
                receiver=AgentType.WRITING,
                message_type=MessageType.OUTLINE_RESPONSE,
                payload={},
                retry_count=-1,
            )

    def test_quality_scores_boundaries(self):
        """Test QualityScores boundary validation."""
        # Valid at boundaries
        scores = QualityScores(
            factual_accuracy=0.0,
            logical_coherence=100.0,
            language_fluency=50.0,
            overall=50.0,
        )
        assert scores.factual_accuracy == 0.0
        assert scores.logical_coherence == 100.0

        # Below 0 should fail
        with pytest.raises(ValidationError):
            QualityScores(
                factual_accuracy=-0.1,
                logical_coherence=50.0,
                language_fluency=50.0,
                overall=50.0,
            )

        # Above 100 should fail
        with pytest.raises(ValidationError):
            QualityScores(
                factual_accuracy=50.0,
                logical_coherence=100.1,
                language_fluency=50.0,
                overall=50.0,
            )

    def test_creation_requirements_tone_validation(self):
        """Test CreationRequirements tone validation."""
        # Valid tones
        for tone in ["formal", "casual", "technical", "conversational"]:
            req = CreationRequirements(tone=tone)
            assert req.tone == tone

        # Invalid tone should fail
        with pytest.raises(ValidationError):
            CreationRequirements(tone="invalid_tone")

    def test_content_outline_metadata(self):
        """Test ContentOutline metadata field."""
        sections = [
            Section(title=f"Section {i}", key_points=["point"], order=i)
            for i in range(3)
        ]
        outline = ContentOutline(
            sections=sections,
            metadata={"author": "test", "created": "2024-01-01"},
        )
        assert outline.metadata["author"] == "test"
        assert len(outline.metadata) == 2

    def test_draft_section_word_count(self):
        """Test DraftSection word count validation."""
        section = DraftSection(
            title="Test",
            content="This is test content",
            word_count=4,
        )
        assert section.word_count == 4

        # Negative word count should fail
        with pytest.raises(ValidationError):
            DraftSection(title="Test", content="Content", word_count=-1)

    def test_review_report_with_suggestions(self):
        """Test ReviewReport with improvement suggestions."""
        scores = QualityScores(
            factual_accuracy=65.0,
            logical_coherence=70.0,
            language_fluency=75.0,
            overall=70.0,
        )
        suggestions = [
            ImprovementSuggestion(
                dimension="accuracy",
                severity="major",
                description="Add citations",
            ),
            ImprovementSuggestion(
                dimension="coherence",
                severity="minor",
                description="Improve transitions",
            ),
        ]
        report = ReviewReport(
            scores=scores,
            suggestions=suggestions,
            strengths=["Clear structure"],
            weaknesses=["Lacks citations"],
            passed=False,
        )
        assert len(report.suggestions) == 2
        assert report.passed is False

    def test_workflow_state_record_with_all_fields(self):
        """Test WorkflowStateRecord with all optional fields populated."""
        context = WorkflowContext(
            workflow_id="wf-123",
            topic="Test topic for content creation",
            requirements=CreationRequirements(),
        )
        sections = [
            Section(title=f"Section {i}", key_points=["point"], order=i)
            for i in range(3)
        ]
        outline = ContentOutline(sections=sections)
        draft_sections = [
            DraftSection(title="Section 0", content="Content " * 100, word_count=100)
        ]
        draft = ContentDraft(
            content="Full content " * 50,
            sections=draft_sections,
            version=1,
        )
        scores = QualityScores(
            factual_accuracy=85.0,
            logical_coherence=90.0,
            language_fluency=88.0,
            overall=87.7,
        )
        review = ReviewReport(scores=scores, passed=True)

        record = WorkflowStateRecord(
            workflow_id="wf-123",
            state=WorkflowState.COMPLETED,
            stage=WorkflowStage.FINALIZATION,
            context=context,
            outline=outline,
            current_draft=draft,
            latest_review=review,
            versions=[
                VersionReference(version_number=1, draft_id="draft-1"),
            ],
            completed_at=datetime.now(),
        )
        assert record.outline is not None
        assert record.current_draft is not None
        assert record.latest_review is not None
        assert len(record.versions) == 1
        assert record.completed_at is not None
