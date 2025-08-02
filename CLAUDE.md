# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python CLI learning project designed for beginners. The project teaches CLI fundamentals and Python programming in an integrated way, preparing students to effectively use modern AI tools that rely heavily on command-line interfaces.

## Essential Commands

### Running the main program
```bash
python hello.py
```

### Installing dependencies
```bash
pip install -r requirements.txt
```
Note: Currently uses only Python standard library, but requirements.txt contains optional development tools (black, pylint, mypy) that are commented out.

### Development tools (if enabled in requirements.txt)
```bash
# Code formatting
black *.py

# Code linting  
pylint *.py

# Type checking
mypy *.py
```

## Architecture and Structure

### Educational Architecture
- **Progressive Learning**: Structured in sections (4-7) with increasing complexity
- **CLI-First Approach**: All examples emphasize command-line usage
- **Hands-on Practice**: Each section includes practical exercises

### Key Files
- `hello.py`: Main educational program demonstrating Python basics and system information
- `chapter1-cli-python-basics.md`: Core tutorial content
- `homework.md`: Practice exercises
- `examples/section4-7/`: Progressive examples organized by learning sections

### Learning Flow
1. CLI basics (sections 1-3): Terminal navigation and file operations
2. Python + CLI integration (sections 4-6): Creating, editing, and running Python files
3. Complete workflow (section 7): End-to-end project development

### Code Style
- Chinese comments and documentation for accessibility
- Detailed docstrings explaining learning objectives
- Extensive inline comments for educational purposes
- Use of emojis and visual separators for engagement

## Development Notes

- Project uses Python 3.6+ with standard library only
- No external dependencies required for core functionality  
- Examples are designed to be run sequentially as part of the learning curriculum
- All file paths should use forward slashes for cross-platform compatibility