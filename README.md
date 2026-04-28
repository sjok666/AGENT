# Multi-Agent Content Creation Platform

A distributed AI system that orchestrates specialized agents to collaboratively produce high-quality content through an event-driven architecture.

## Overview

The Multi-Agent Content Creation Platform implements a pipeline architecture where four specialized agents work in sequence with feedback loops to iteratively improve content quality:

- **Planning Agent**: Analyzes topics and creates structured content outlines
- **Writing Agent**: Generates content drafts based on outlines
- **Review Agent**: Evaluates content quality across multiple dimensions (factual accuracy, logical coherence, language fluency)
- **Optimization Agent**: Improves content based on review feedback

## Key Features

- **Event-Driven Architecture**: Asynchronous agent communication through structured messages
- **Quality-First Iteration**: Content loops through review-optimization cycles until quality thresholds are met
- **State Persistence**: All workflow states are persisted for recovery and auditing
- **Observable by Design**: Comprehensive logging and metrics collection
- **Concurrent Workflows**: Support for multiple simultaneous content creation tasks
- **Version Management**: Track and compare all content iterations
- **Template Support**: Predefined and custom templates for different content types

## Architecture

The system follows a layered architecture:

1. **API Gateway**: Validates input and routes requests
2. **Workflow Manager**: Orchestrates agent execution and manages state transitions
3. **Message Bus**: Handles inter-agent communication with retry logic
4. **Agents**: Specialized components for planning, writing, reviewing, and optimizing
5. **Persistence Layer**: State store, version store, and log store
6. **Monitoring Service**: Collects metrics and generates performance alerts

## Requirements

- Python 3.10 or higher
- Dependencies listed in `pyproject.toml`

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd multi-agent-content-creator

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run unit tests only
pytest -m unit

# Run property-based tests only
pytest -m property

# Run with coverage
pytest --cov=src --cov-report=html
```

### Code Quality

```bash
# Format code with Black
black src/ tests/

# Type checking with mypy
mypy src/

# Linting with pylint
pylint src/
```

## Project Structure

```
multi-agent-content-creator/
├── src/                          # Source code
│   ├── agents/                   # Agent implementations
│   ├── models/                   # Data models and types
│   ├── messaging/                # Message bus implementation
│   ├── workflow/                 # Workflow manager and state machine
│   ├── persistence/              # State, version, and log stores
│   ├── quality/                  # Quality evaluation logic
│   ├── observability/            # Logging and metrics
│   ├── config/                   # Configuration management
│   ├── templates/                # Template management
│   ├── output/                   # Content generation and export
│   ├── versioning/               # Version management
│   ├── error/                    # Error handling
│   ├── api/                      # REST API gateway
│   └── utils/                    # Utility functions
├── tests/                        # Test suite
│   ├── unit/                     # Unit tests
│   ├── property/                 # Property-based tests
│   └── integration/              # Integration tests
├── .data/                        # Runtime data (gitignored)
│   ├── workflows/                # Workflow state files
│   ├── versions/                 # Content versions
│   ├── logs/                     # Log files
│   ├── metrics/                  # Metrics data
│   └── templates/                # Custom templates
├── pyproject.toml                # Project configuration
└── README.md                     # This file
```

## Design Principles

1. **Separation of Concerns**: Each agent has a single, well-defined responsibility
2. **Asynchronous Communication**: Agents communicate through structured messages without blocking
3. **State Persistence**: All workflow states are persisted to enable recovery and auditing
4. **Observable by Design**: Every operation is logged and traceable
5. **Fail-Safe**: Graceful degradation with retry mechanisms and error recovery

## Quality Standards

Content is evaluated across three dimensions:

- **Factual Accuracy** (35% weight): Verifiable claims, citations, consistency
- **Logical Coherence** (35% weight): Flow, argument structure, transitions
- **Language Fluency** (30% weight): Grammar, vocabulary, readability, tone

Quality thresholds:
- **Fast Mode**: 60 points
- **Standard Mode**: 70 points (default)
- **High-Quality Mode**: 85 points

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please read the contributing guidelines before submitting pull requests.

## Support

For issues, questions, or feature requests, please open an issue on the project repository.
