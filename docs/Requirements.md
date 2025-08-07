# Requirements

## Project Overview

**Project Name:** count-words  
**Description:** A simple command-line interface (CLI) tool to count the number of words in a block of text  

## Functional Requirements

### 1. Word Counting Functionality

- **Description:** The system shall count the number of words in a given text string
- **Input:** Text string provided as command-line argument
- **Output:** Integer representing the word count
- **Example:** `count-words "This is my example."` → `4`

### 2. Command-Line Interface

- **Description:** The system shall provide a command-line interface accessible via `count-words` command
- **Usage Pattern:** `count-words "text to count"`
- **Arguments:**
  - Positional argument: `text` (required) - The text to count words in
  - Optional argument: `--version` - Display version information
  - Optional argument: `--help` - Display help information

### 3. Help and Version Information

- **Description:** The system shall provide help and version information
- **Help Command:** `count-words --help` displays usage instructions
- **Version Command:** `count-words --version` displays version number (0.1.0)

### 4. Text Processing Rules

- **Description:** The system shall handle various text formatting scenarios
- **Requirements:**
  - Count words separated by any whitespace (spaces, tabs, newlines)
  - Handle multiple consecutive spaces correctly
  - Handle punctuation appropriately (punctuation attached to words)
  - Return 0 for empty or None input
  - Handle Unicode text properly

## Non-Functional Requirements

### 1. Platform Compatibility

- **Description:** The system shall be compatible with multiple platforms
- **Requirements:**
  - Support Python 3.8 and above
  - Compatible with macOS, Linux, and Windows
  - Cross-platform shell compatibility

### 2. Testing

- **Description:** The code shall be maintainable and testable
- **Requirements:**
  - Modular architecture with separation of concerns
  - Comprehensive unit test coverage (>90%)
  - Clear documentation and docstrings
  - Follow PEP 8 coding standards

## Technical Requirements

### 1. Development Environment

- **Package Manager:** uv (Ultrafast Python package installer and resolver)
- **Build System:** Hatchling
- **Configuration:** pyproject.toml format
- **Virtual Environment:** Managed by uv

### 2. Dependencies

- **Runtime Dependencies:** None (uses only Python standard library)
- **Development Dependencies:**
  - pytest (>=6.0) - Testing framework
  - black - Code formatting
  - flake8 - Code linting

### 3. Project Structure

```
count-words/
├── .gitignore
├── pyproject.toml          # Project configuration
├── README.md               # User documentation
├── requirements.txt        # Development dependencies
├── count_words/            # Main package
│   ├── __init__.py        # Package initialization
│   ├── cli.py             # Command-line interface
│   └── counter.py         # Word counting logic
├── tests/                  # Test suite
│   ├── __init__.py
│   └── test_counter.py    # Unit tests
└── docs/                   # Documentation
    └── Requirements.md     # This file
```

### TR-004: Testing Requirements
- **Unit Tests:** All public functions must have unit tests
- **Test Coverage:** Minimum 90% code coverage
- **Test Cases:** Must cover:
  - Normal operation with various text inputs
  - Edge cases (empty strings, None values)
  - Whitespace handling (spaces, tabs, newlines)
  - Punctuation handling
  - Unicode text support

### TR-005: Installation and Distribution
- **Installation Method:** `uv sync` for development setup
- **Package Distribution:** Installable Python package
- **Console Script:** Registered as `count-words` command
- **Entry Point:** `count_words.cli:main`

## Implementation Details

### Word Counting Algorithm
The system implements two word counting approaches:

1. **Primary Algorithm (`count_words`):**
   - Uses Python's `str.split()` method
   - Splits on any whitespace character
   - Filters out empty strings
   - Simple and efficient for most use cases

2. **Advanced Algorithm (`count_words_advanced`):**
   - Uses regular expressions with word boundaries
   - Pattern: `r'\b\w+\b'`
   - More sophisticated punctuation handling
   - Available for future enhancements

### CLI Implementation

- Uses Python's `argparse` module
- Implements help text and version information
- Single required positional argument for text input
- Outputs word count as integer to stdout

## Quality Assurance

### Testing Strategy
- Unit testing with pytest framework
- Test-driven development approach
- Comprehensive test suite covering:
  - Basic functionality
  - Edge cases
  - Error conditions
  - Different text formats

### Code Quality
- Follows PEP 8 style guidelines
- Type hints where appropriate
- Comprehensive docstrings
- Linting with flake8
- Code formatting with black

## Deployment and Usage

### Installation Commands
```bash
# Development setup
uv sync

# Run the CLI tool
uv run count-words "text to count"

# Run with reinstall (if needed)
uv run --reinstall count-words "text to count"

# Direct script execution
.venv/bin/count-words "text to count"

# Run tests
uv run pytest tests/ -v
```

### Usage Examples

```bash
# Basic usage
count-words "This is my example."
# Output: 4

# With punctuation
count-words "Hello, world!"
# Output: 2

# Multiple sentences
count-words "This is my example. It has multiple sentences!"
# Output: 9

# Help information
count-words --help

# Version information
count-words --version
```

## Future Enhancements

### Potential Features
- Support for file input (`count-words --file input.txt`)
- Multiple output formats (JSON, CSV)
- Character and line counting options
- Regex-based word definition customization
- Batch processing of multiple files
- Performance optimizations for large files

### API Extensions
- Python API for programmatic usage
- Plugin system for custom word counting rules
- Integration with text processing pipelines

## Success Criteria

The project is considered successful when:
1. All functional requirements are implemented and tested
2. CLI tool correctly counts words according to specified rules
3. Installation and usage via uv works seamlessly
4. Test suite passes with >90% coverage
5. Code meets quality standards (linting and formatting)
6. Documentation is complete and accurate
7. Package can be distributed and installed on target platforms
