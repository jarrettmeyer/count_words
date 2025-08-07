# Count Words CLI

A simple command-line tool to count the number of words in a block of text.

## Installation

### Using uv (recommended)

```bash
uv sync
uv run count-words "This is my example."
```

### Traditional pip installation

```bash
pip install -e .
```

## Usage

```bash
count-words "This is my example."
```

Output:
```
4
```

## Features

- Count words in text provided as command-line argument
- Simple and lightweight
- Cross-platform compatibility

## Development

### Using uv

To set up the development environment:

```bash
uv sync
```

To run the CLI during development:

```bash
uv run count-words "your text here"
```

To run tests:

```bash
uv run pytest
```

### Traditional approach

To install in development mode:

```bash
pip install -e .
```

## License

MIT License
