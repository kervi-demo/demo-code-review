# Development Guide

Guidelines for contributing to and developing the demo-code-review project.

## 🌿 Branching Strategy

This project follows a feature branch workflow:

### Main Branch
- `main`: Production-ready code
- Always stable and deployable
- Protected from direct commits

### Feature Branches
- Create a new branch for each feature or bug fix
- Naming convention: `feature/description` or `fix/description`
- Examples:
  - `feature/add-user-api`
  - `fix/sql-injection`
  - `feature/rate-limiting`

### Workflow

1. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes:**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   ```

3. **Push to remote:**
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create a Pull Request:**
   - Go to GitHub repository
   - Click "New Pull Request"
   - Select your feature branch
   - Add description and submit

5. **Merge after review:**
   - Wait for code review
   - Address any feedback
   - Merge to main branch

## 📝 Commit Message Conventions

Use clear, descriptive commit messages:

**Format:**
```
Type: Brief description

Detailed explanation (if needed)
```

**Types:**
- `Add:` New feature or functionality
- `Fix:` Bug fix
- `Update:` Update existing functionality
- `Remove:` Remove code or files
- `Refactor:` Code refactoring
- `Docs:` Documentation changes
- `Security:` Security improvements

**Examples:**
```bash
git commit -m "Add: API authentication using API keys"
git commit -m "Fix: SQL injection vulnerability in user query"
git commit -m "Security: Disable debug mode in production"
```

## 🧪 Testing

### Manual Testing

Test the API endpoint:

```bash
# Valid request
curl -H "X-API-Key: your-secret-api-key-here" \
     http://127.0.0.1:5000/api/user/1

# Invalid API key
curl http://127.0.0.1:5000/api/user/1

# Invalid user ID
curl -H "X-API-Key: your-secret-api-key-here" \
     http://127.0.0.1:5000/api/user/abc
```

### Writing Unit Tests

Create `test_user_api.py`:

```python
import unittest
from user_api import app, get_user_by_id

class TestUserAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        self.api_key = "your-secret-api-key-here"
    
    def test_valid_user(self):
        response = self.app.get('/api/user/1', 
                               headers={'X-API-Key': self.api_key})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data['success'])
    
    def test_invalid_api_key(self):
        response = self.app.get('/api/user/1')
        self.assertEqual(response.status_code, 401)
    
    def test_invalid_user_id(self):
        response = self.app.get('/api/user/abc',
                               headers={'X-API-Key': self.api_key})
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
```

Run tests:
```bash
python test_user_api.py
```

## 🔧 Code Style

### Python Style Guide

Follow [PEP 8](https://pep8.org/) guidelines:

- Use 4 spaces for indentation
- Maximum line length: 79 characters
- Use descriptive variable names
- Add docstrings to functions

**Example:**
```python
def get_user_by_id(user_id):
    """
    Get user information by ID.
    
    Args:
        user_id (int): The user's unique identifier
        
    Returns:
        tuple: User data tuple or None if not found
    """
    # Function code
```

### Linting

Use `pylint` or `flake8`:

```bash
pip install pylint
pylint user_api.py

pip install flake8
flake8 user_api.py
```

## 📦 Dependencies

### Adding New Dependencies

1. **Install the package:**
   ```bash
   pip install package-name
   ```

2. **Update requirements.txt:**
   ```bash
   pip freeze > requirements.txt
   ```

3. **Document the dependency:**
   - Add to README.md
   - Note why it's needed

### Current Dependencies

- `flask`: Web framework

## 🐛 Debugging

### Enable Debug Mode (Development Only)

```python
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
```

### Using Python Debugger

```python
import pdb

def get_user_by_id(user_id):
    pdb.set_trace()  # Debugger will stop here
    # Your code
```

### Logging

Add logging for debugging:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Fetching user with ID: {user_id}")
```

## 🚀 Deployment

### Local Development

```bash
python user_api.py
```

### Production Deployment

Use a production WSGI server:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 user_api:app
```

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "user_api:app"]
```

Build and run:
```bash
docker build -t demo-code-review .
docker run -p 8000:8000 demo-code-review
```

## 📋 Code Review Checklist

Before submitting a Pull Request:

- [ ] Code follows PEP 8 style guide
- [ ] All functions have docstrings
- [ ] No hardcoded secrets or credentials
- [ ] Input validation is implemented
- [ ] Error handling is proper
- [ ] Tests are written and passing
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] No debug code left in
- [ ] Security implications considered

## 🤝 Getting Help

- Check existing [GitHub Issues](https://github.com/kervi-demo/demo-code-review/issues)
- Read the [Troubleshooting Guide](Troubleshooting.md)
- Create a new issue with details

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Git Branching Model](https://nvie.com/posts/a-successful-git-branching-model/)
- [Python Testing Guide](https://docs.python.org/3/library/unittest.html)

---

[← Back to Home](Home.md) | [Next: Troubleshooting →](Troubleshooting.md)
