# Contributing to File Organizer Pro

First off, thank you for considering contributing to File Organizer Pro! It's people like you that make File Organizer Pro such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to support@fileorganizerpro.com.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots and animated GIFs if possible**
* **Include log files from the logs/ directory**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and explain which behavior you expected to see instead**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the Python style guide (PEP 8)
* Include thoughtfully-worded, well-structured tests
* Document new code based on the documentation style guide
* End all files with a newline

## Development Setup

### Prerequisites

* Python 3.8 or higher
* Git
* Virtual environment tool

### Setting Up Your Development Environment

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/file-organizer-pro.git
   cd file-organizer-pro
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If available
   ```

5. Create a branch for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_file_organizer.py
```

### Code Style

We follow PEP 8 style guide. Please ensure your code adheres to it:

```bash
# Check code style
pylint src/

# Auto-format code
black src/
```

### Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

Example:
```
Add duplicate file removal feature

- Implement safe deletion with confirmation
- Add undo functionality
- Include comprehensive tests
- Update documentation

Fixes #123
```

## Project Structure

```
file_organizer_pro/
├── src/
│   ├── main.py              # Main application
│   ├── image_processing.py  # Image analysis
│   └── utils.py            # Utilities
├── tests/                   # Test files
├── docs/                    # Documentation
├── assets/                  # Icons, images
└── requirements.txt         # Dependencies
```

## Adding New Features

### New File Category

To add a new file category:

1. Edit `src/main.py`
2. Find the `FileAnalyzer.__init__` method
3. Add your category to the `self.categories` dictionary:
   ```python
   self.categories = {
       # ... existing categories ...
       'YourCategory': ['.ext1', '.ext2', '.ext3'],
   }
   ```

### New Visualization

To add a new visualization:

1. Edit `src/main.py`
2. Add a method to the `DataVisualizer` class:
   ```python
   def create_your_visualization(self, df: pd.DataFrame) -> Figure:
       """Your visualization description"""
       fig = Figure(figsize=(12, 6))
       # Your plotting code here
       return fig
   ```

3. Update the GUI to include a button for your visualization

### New Analysis Tool

1. Add your analysis logic to `FileAnalyzer` class
2. Create a method in `FileOrganizerGUI` to trigger it
3. Add a menu item or button to access the feature
4. Write tests for your new functionality

## Testing Guidelines

* Write tests for all new features
* Maintain or improve code coverage
* Test edge cases and error conditions
* Use descriptive test names
* Include docstrings in test functions

Example test:
```python
def test_file_categorization_for_images(self):
    """Test that image files are correctly categorized"""
    analyzer = FileAnalyzer()
    
    # Test various image formats
    assert analyzer.get_file_category('photo.jpg') == 'Images'
    assert analyzer.get_file_category('image.png') == 'Images'
    assert analyzer.get_file_category('graphic.gif') == 'Images'
```

## Documentation

* Update README.md if you change functionality
* Update USER_MANUAL.md for user-facing features
* Add docstrings to all functions and classes
* Include type hints where applicable
* Comment complex algorithms

### Docstring Format

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Longer description if needed, explaining what the function
    does, any important considerations, etc.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When parameter is invalid
    """
    pass
```

## Review Process

1. Create a pull request with your changes
2. Ensure all tests pass
3. Wait for code review
4. Address any feedback
5. Once approved, your PR will be merged

## Community

* GitHub Discussions: For questions and discussions
* Discord: For real-time chat (link in README)
* Email: For private inquiries

## Recognition

Contributors are recognized in:
* README.md contributors section
* Release notes
* GitHub contributors page

## Questions?

Don't hesitate to ask! You can:
* Open an issue with the question label
* Ask in GitHub Discussions
* Join our Discord server
* Email us

Thank you for contributing to File Organizer Pro! 🎉
