# Learn Claude Code

A Python project for learning and exploring Claude API integration with LangChain and LangGraph.

---

## Overview

This project demonstrates best practices for working with Claude, LangChain, and LangGraph in Python. It includes examples, utilities, and notebooks for building AI-powered applications.

---

## Project Structure

```
learnClaudeCode/
├── README.md                 # Project documentation
├── CLAUDE.md                 # Project standards and guidelines
├── pyproject.toml            # Project configuration and dependencies
├── .python-version           # Python version specification
├── Airflow_Project/          # Airflow-related examples and utilities
├── notebooks/                # Jupyter notebooks for exploration
├── scripts/                  # Standalone Python scripts
└── .venv/                    # Virtual environment (isolated dependencies)
```

---

## Setup Instructions

### Prerequisites
- Python 3.x installed
- `uv` package manager (fast Python package manager)

### Installation

1. **Install dependencies with `uv`:**
   ```bash
   uv sync
   ```

2. **Install additional packages as needed:**
   ```bash
   uv add langchain-anthropic
   uv add langchain
   uv add langgraph
   uv add python-dotenv
   uv add ipykernel
   ```

3. **Verify installation:**
   ```bash
   uv --version
   ```

---

## Configuration

### Environment Variables

Create a `.env` file in the project root with your Claude API credentials:
```
ANTHROPIC_API_KEY=your_key_here
```

Use `python-dotenv` to load these variables:
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## Usage

### Running Scripts

Execute Python scripts from the project:
```bash
python scripts/your_script.py
```

### Using Jupyter Notebooks

Start Jupyter with the virtual environment kernel:
```bash
jupyter notebook
```

Select the `learnClaudeCode` kernel when opening notebooks.

---

## Coding Standards

This project adheres to the following standards:

- **PEP 8 Compliance:** Follow Python style guidelines
- **Type Annotations:** Use type hints for functions and classes
- **Docstrings:** Document all public functions and classes (PEP 257)
- **Naming Conventions:**
  - `snake_case` for functions and methods
  - `PascalCase` for classes
- **Error Handling:** Use exceptions thoughtfully
- **Immutability:** Prefer immutable data structures when possible

---

## Dependencies

Key dependencies used in this project:

- **langchain** - LLM framework for building applications
- **langchain-anthropic** - Claude integration with LangChain
- **langgraph** - Graph-based workflow management
- **python-dotenv** - Environment variable management
- **ipykernel** - Jupyter kernel support

For a complete list of dependencies, see `pyproject.toml`.

---

## Resources

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 257 – Docstring Conventions](https://peps.python.org/pep-0257/)
- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Claude API Documentation](https://docs.anthropic.com/)
- [Python Official Documentation](https://docs.python.org/3/)

---

## Contribution Guidelines

1. Follow the coding standards outlined in `CLAUDE.md`
2. Use descriptive commit messages
3. Create branches for new features and bug fixes
4. Keep the main branch stable
5. Document your changes in relevant README files

---

## License

[Specify your license here]

---

*For questions or suggestions, contact the project maintainer.*
