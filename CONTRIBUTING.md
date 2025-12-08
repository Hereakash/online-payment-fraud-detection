# Contributing to Online Payment Fraud Detection

First off, thank you for considering contributing to this project! It's people like you that make this tool better for everyone.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Documentation](#documentation)

## 📜 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behaviors include:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behaviors include:**
- Trolling, insulting/derogatory comments, and personal or political attacks
- Public or private harassment
- Publishing others' private information without explicit permission
- Other conduct which could reasonably be considered inappropriate

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic understanding of machine learning concepts
- Familiarity with Python libraries (pandas, scikit-learn, streamlit)

### First Time Contributors

If you're new to open source, check out these resources:
- [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/)
- [First Timers Only](https://www.firsttimersonly.com/)
- [GitHub Flow Guide](https://guides.github.com/introduction/flow/)

## 🤝 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Screenshots** (if applicable)
- **Environment details** (OS, Python version, package versions)
- **Error messages or logs**

**Template:**
```markdown
**Description:**
Brief description of the bug

**Steps to Reproduce:**
1. Go to '...'
2. Click on '...'
3. See error

**Expected Behavior:**
What you expected to happen

**Actual Behavior:**
What actually happened

**Environment:**
- OS: [e.g., Windows 10, Ubuntu 20.04]
- Python Version: [e.g., 3.9.7]
- Browser: [e.g., Chrome 95.0]

**Screenshots:**
Add screenshots if applicable

**Additional Context:**
Any other relevant information
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** explaining why this enhancement would be useful
- **Possible implementation** if you have ideas
- **Alternatives considered**

### Code Contributions

1. **Find an issue** to work on or create a new one
2. **Comment** on the issue to let others know you're working on it
3. **Fork** the repository
4. **Create a branch** for your changes
5. **Make your changes** following our coding standards
6. **Test** your changes thoroughly
7. **Submit a pull request**

## 🛠️ Development Setup

### 1. Fork and Clone

```bash
# Fork the repo on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/online-payment-fraud-detection.git
cd online-payment-fraud-detection

# Add upstream remote
git remote add upstream https://github.com/Hereakash/online-payment-fraud-detection.git
```

### 2. Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# Install development dependencies (if available)
pip install -r requirements-dev.txt  # Optional
```

### 4. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

## 🔄 Pull Request Process

### Before Submitting

- [ ] Code follows the project's style guidelines
- [ ] Self-review of your own code completed
- [ ] Comments added for complex code sections
- [ ] Documentation updated (if applicable)
- [ ] No new warnings generated
- [ ] Tests added for new functionality
- [ ] All tests pass locally
- [ ] Branch is up to date with main branch

### Submitting the PR

1. **Push your branch** to your fork
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request** on GitHub
   - Use a clear, descriptive title
   - Reference any related issues (#issue-number)
   - Describe your changes in detail
   - Include screenshots for UI changes
   - List any breaking changes

3. **PR Template:**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix (non-breaking change fixing an issue)
   - [ ] New feature (non-breaking change adding functionality)
   - [ ] Breaking change (fix or feature causing existing functionality to change)
   - [ ] Documentation update
   
   ## Related Issues
   Fixes #(issue number)
   
   ## How Has This Been Tested?
   Describe the tests you ran
   
   ## Screenshots (if applicable)
   Add screenshots here
   
   ## Checklist
   - [ ] My code follows the style guidelines
   - [ ] I have performed a self-review
   - [ ] I have commented my code where necessary
   - [ ] I have updated the documentation
   - [ ] My changes generate no new warnings
   - [ ] I have added tests that prove my fix/feature works
   - [ ] New and existing unit tests pass locally
   ```

4. **Respond to feedback** from reviewers promptly
5. **Update your PR** as requested

## 📝 Coding Standards

### Python Style Guide

Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) guidelines:

```python
# Good
def calculate_fraud_score(transaction_data, model):
    """
    Calculate fraud probability for a transaction.
    
    Args:
        transaction_data (np.array): Prepared transaction features
        model: Trained ML model
        
    Returns:
        float: Fraud probability score
    """
    prediction = model.predict_proba(transaction_data)[0][1]
    return prediction

# Bad
def calc(d,m):
    p=m.predict_proba(d)[0][1]
    return p
```

### Code Organization

- **Functions**: Keep functions small and focused (single responsibility)
- **Comments**: Use docstrings for functions/classes, inline comments for complex logic
- **Naming**: Use descriptive names (snake_case for functions/variables, PascalCase for classes)
- **Imports**: Group imports (standard library, third-party, local)

### Streamlit Best Practices

```python
# Use caching for expensive operations
@st.cache_data
def load_large_dataset():
    return pd.read_csv('large_file.csv')

@st.cache_resource
def load_ml_model():
    return joblib.load('model.pkl')

# Use forms for multiple inputs
with st.form("my_form"):
    input1 = st.text_input("Input 1")
    input2 = st.number_input("Input 2")
    submit = st.form_submit_button("Submit")
```

## 🧪 Testing Guidelines

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_model.py

# Run with coverage
python -m pytest --cov=.
```

### Writing Tests

```python
import pytest
from app import prepare_input_data, make_prediction

def test_prepare_input_data():
    """Test input data preparation"""
    result = prepare_input_data(
        step=1, tx_type="TRANSFER", amount=100.0,
        sender="C123", receiver="C456",
        oldbalance_org=1000.0, newbalance_orig=900.0,
        oldbalance_dest=500.0, newbalance_dest=600.0,
        is_flagged=False
    )
    assert result.shape == (1, 10)
    assert result[0][2] == 100.0  # amount

def test_fraud_detection():
    """Test fraud detection on known fraudulent transaction"""
    # Add test logic here
    pass
```

### Test Coverage

- Aim for at least 80% code coverage
- Test edge cases and error conditions
- Include integration tests for key workflows

## 📚 Documentation

### Code Documentation

```python
def complex_function(param1, param2, param3=None):
    """
    Brief description of the function.
    
    Detailed explanation of what the function does, including any
    important information about its behavior or side effects.
    
    Args:
        param1 (type): Description of param1
        param2 (type): Description of param2
        param3 (type, optional): Description of param3. Defaults to None.
        
    Returns:
        type: Description of return value
        
    Raises:
        ValueError: Description of when this error is raised
        
    Example:
        >>> result = complex_function(1, 2, 3)
        >>> print(result)
        6
    """
    # Implementation
    pass
```

### README Updates

- Update README.md for new features
- Add examples for new functionality
- Update installation instructions if dependencies change

### Commit Messages

Use conventional commit format:

```
type(scope): subject

body

footer
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(model): add random forest classifier option

Added support for RandomForestClassifier as an alternative
to DecisionTreeClassifier for fraud detection.

Closes #123
```

```
fix(app): resolve balance calculation error

Fixed incorrect balance calculation for CASH_IN transactions
that was causing false positives in fraud detection.

Fixes #456
```

## 🎯 Areas for Contribution

### High Priority

- [ ] Improve model accuracy with advanced algorithms
- [ ] Add comprehensive test suite
- [ ] Implement API endpoints for external integration
- [ ] Add more visualization options
- [ ] Performance optimization for large datasets

### Medium Priority

- [ ] Multi-language support
- [ ] Docker containerization
- [ ] CI/CD pipeline setup
- [ ] Enhanced error handling
- [ ] User authentication system

### Low Priority

- [ ] Mobile-responsive improvements
- [ ] Dark mode support
- [ ] Export reports in multiple formats
- [ ] Email notification system
- [ ] Advanced analytics dashboard

## 💬 Getting Help

- **Questions?** Open a [GitHub Discussion](https://github.com/Hereakash/online-payment-fraud-detection/discussions)
- **Issues?** Check [existing issues](https://github.com/Hereakash/online-payment-fraud-detection/issues)
- **Chat:** Join our community chat (if available)

## 🏆 Recognition

Contributors will be recognized in:
- GitHub contributors page
- README.md acknowledgments section
- Release notes for significant contributions

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing! 🎉**

Your efforts help make this project better for everyone in the community.
