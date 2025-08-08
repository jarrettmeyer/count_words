# Requirements

## Project Overview

**Project Name:** count-words  
**Description:** A simple command-line interface (CLI) tool to count the number of words in a block of text. This is a tutorial project to demonstrate basic Python CLI development. As such, it is not intended for production use.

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

### 1. Development Environment

- **Package Manager:** uv
- **Build System:** Hatchling
- **Configuration:** pyproject.toml format
- **Virtual Environment:** uv (e.g. `uv venv` or `uv sync`)

### 2. Dependencies

- **Runtime Dependencies:** None (uses only Python standard library)
- **Development Dependencies:**
  - ruff - Code formatting and linting

## Deployment and Usage

### Installation Commands

```bash
# Development setup
uv sync

# Run the CLI tool
uv run count-words "text to count"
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
