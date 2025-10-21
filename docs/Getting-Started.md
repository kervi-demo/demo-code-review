# Getting Started

This guide will help you set up and run the demo-code-review project on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.7+**: [Download Python](https://www.python.org/downloads/)
- **pip**: Python package installer (usually comes with Python)
- **Git**: [Download Git](https://git-scm.com/downloads)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/kervi-demo/demo-code-review.git
cd demo-code-review
```

### 2. Create a Virtual Environment (Optional but Recommended)

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install flask
```

### 4. Set Up the Database

Create a sample SQLite database for testing:

```bash
python -c "
import sqlite3
conn = sqlite3.connect('users.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)''')
cursor.execute('INSERT INTO users (id, name, email) VALUES (1, \"John Doe\", \"john@example.com\")')
cursor.execute('INSERT INTO users (id, name, email) VALUES (2, \"Jane Smith\", \"jane@example.com\")')
conn.commit()
conn.close()
print('Database created successfully!')
"
```

### 5. Configure API Key

Edit `user_api.py` and set your API key:

```python
API_KEY = "your-secret-api-key-here"  # Change this to a secure key
```

**Important**: In production, store the API key in environment variables, not in code!

## Running the Application

Start the Flask application:

```bash
python user_api.py
```

You should see output similar to:
```
 * Running on http://127.0.0.1:5000
```

## Testing the API

### Using curl

```bash
# Test the API endpoint (replace with your API key)
curl -H "X-API-Key: your-secret-api-key-here" http://127.0.0.1:5000/api/user/1
```

### Using Python requests

```python
import requests

headers = {'X-API-Key': 'your-secret-api-key-here'}
response = requests.get('http://127.0.0.1:5000/api/user/1', headers=headers)
print(response.json())
```

### Expected Response

```json
{
  "success": true,
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

## Next Steps

- Read the [API Documentation](API-Documentation.md) for detailed endpoint information
- Review the [Security Guide](Security-Guide.md) to understand security features
- Check the [Development Guide](Development-Guide.md) if you want to contribute

## Common Issues

If you encounter issues, see the [Troubleshooting](Troubleshooting.md) guide.

---

[← Back to Home](Home.md)
