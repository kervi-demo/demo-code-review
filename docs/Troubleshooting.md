# Troubleshooting

Common issues and solutions for the demo-code-review project.

## 🔴 Installation Issues

### Python Not Found

**Error:**
```
python: command not found
```

**Solution:**
- Install Python from [python.org](https://www.python.org/downloads/)
- On macOS, try `python3` instead of `python`
- Verify installation: `python --version` or `python3 --version`

### pip Not Found

**Error:**
```
pip: command not found
```

**Solution:**
```bash
# On macOS/Linux
python3 -m ensurepip --upgrade

# On Windows
python -m ensurepip --upgrade
```

### Flask Installation Fails

**Error:**
```
ERROR: Could not find a version that satisfies the requirement flask
```

**Solution:**
```bash
# Upgrade pip first
pip install --upgrade pip

# Then install Flask
pip install flask
```

## 🔴 Database Issues

### Database File Not Found

**Error:**
```
sqlite3.OperationalError: unable to open database file
```

**Solution:**

1. **Check if database exists:**
   ```bash
   ls -la users.db
   ```

2. **Create the database:**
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
   cursor.execute('INSERT INTO users VALUES (1, \"John Doe\", \"john@example.com\")')
   cursor.execute('INSERT INTO users VALUES (2, \"Jane Smith\", \"jane@example.com\")')
   conn.commit()
   conn.close()
   "
   ```

3. **Check file permissions:**
   ```bash
   chmod 644 users.db
   ```

### Table Not Found

**Error:**
```
sqlite3.OperationalError: no such table: users
```

**Solution:**

Recreate the database with the correct schema (see above).

## 🔴 API Issues

### 401 Unauthorized Error

**Error Response:**
```json
{
  "success": false,
  "error": "Unauthorized"
}
```

**Causes & Solutions:**

1. **Missing API Key:**
   ```bash
   # Wrong
   curl http://127.0.0.1:5000/api/user/1
   
   # Correct
   curl -H "X-API-Key: your-secret-api-key-here" \
        http://127.0.0.1:5000/api/user/1
   ```

2. **Incorrect API Key:**
   - Check the `API_KEY` value in `user_api.py`
   - Ensure header value matches exactly
   - API keys are case-sensitive

3. **Wrong Header Name:**
   ```bash
   # Wrong
   curl -H "API-Key: your-secret-api-key-here" ...
   
   # Correct
   curl -H "X-API-Key: your-secret-api-key-here" ...
   ```

### 400 Bad Request Error

**Error Response:**
```json
{
  "success": false,
  "error": "Invalid user ID format. Must be a positive integer."
}
```

**Causes & Solutions:**

1. **Non-numeric User ID:**
   ```bash
   # Wrong
   curl -H "X-API-Key: ..." http://127.0.0.1:5000/api/user/abc
   
   # Correct
   curl -H "X-API-Key: ..." http://127.0.0.1:5000/api/user/1
   ```

2. **Negative or Zero User ID:**
   ```bash
   # Wrong
   curl -H "X-API-Key: ..." http://127.0.0.1:5000/api/user/0
   curl -H "X-API-Key: ..." http://127.0.0.1:5000/api/user/-1
   
   # Correct (positive integers only)
   curl -H "X-API-Key: ..." http://127.0.0.1:5000/api/user/1
   ```

### 404 Not Found Error

**Error Response:**
```json
{
  "success": false,
  "error": "User not found"
}
```

**Causes & Solutions:**

1. **User Doesn't Exist:**
   - Check which users exist in the database
   - Query the database directly:
   ```bash
   sqlite3 users.db "SELECT * FROM users;"
   ```

2. **Wrong Endpoint:**
   ```bash
   # Wrong
   curl http://127.0.0.1:5000/user/1
   
   # Correct
   curl http://127.0.0.1:5000/api/user/1
   ```

### Connection Refused

**Error:**
```
curl: (7) Failed to connect to 127.0.0.1 port 5000: Connection refused
```

**Causes & Solutions:**

1. **Server Not Running:**
   ```bash
   # Start the server
   python user_api.py
   ```

2. **Wrong Port:**
   - Check which port the server is running on
   - Default is 5000
   - Look for "Running on http://127.0.0.1:XXXX" in server output

3. **Firewall Blocking:**
   - Allow Python through firewall
   - On macOS: System Preferences → Security & Privacy → Firewall

## 🔴 Runtime Errors

### Import Error: No module named 'flask'

**Error:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install flask

# If using virtual environment, activate it first
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### Address Already in Use

**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**

1. **Find and kill the process:**
   ```bash
   # macOS/Linux
   lsof -ti:5000 | xargs kill -9
   
   # Or change the port
   python -c "
   from user_api import app
   app.run(debug=False, host='127.0.0.1', port=5001)
   "
   ```

2. **Change the port in code:**
   ```python
   # user_api.py
   app.run(debug=False, host='127.0.0.1', port=5001)
   ```

## 🔴 Development Issues

### Changes Not Reflecting

**Problem:** Code changes don't appear when testing.

**Solutions:**

1. **Restart the server:**
   - Press `Ctrl+C` to stop
   - Run `python user_api.py` again

2. **Clear browser cache:**
   - Hard refresh: `Cmd+Shift+R` (Mac) or `Ctrl+Shift+R` (Windows)

3. **Check you're editing the right file:**
   ```bash
   pwd  # Verify current directory
   ```

### Virtual Environment Not Activating

**Problem:** Dependencies not found even after installation.

**Solution:**

```bash
# Create new virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Verify it's activated (you should see (venv) in prompt)
which python  # macOS/Linux
where python  # Windows

# Install dependencies
pip install flask
```

## 🔍 Debugging Tips

### Enable Verbose Logging

Add to `user_api.py`:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# In your functions
logger.debug(f"Received request for user {user_id}")
```

### Test Database Directly

```bash
# Open SQLite database
sqlite3 users.db

# Run queries
sqlite> SELECT * FROM users;
sqlite> .schema users
sqlite> .exit
```

### Check Python Version

```bash
python --version
# or
python3 --version

# Should be 3.7 or higher
```

### Verify Dependencies

```bash
pip list
pip show flask
```

## 📞 Getting More Help

If you're still experiencing issues:

1. **Check existing issues:**
   - [GitHub Issues](https://github.com/kervi-demo/demo-code-review/issues)

2. **Create a new issue with:**
   - Error message (full stack trace)
   - Steps to reproduce
   - Python version
   - Operating system
   - What you've tried

3. **Provide context:**
   ```bash
   # Include this information
   python --version
   pip list
   cat user_api.py  # Relevant code sections
   ```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Python Documentation](https://docs.python.org/3/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/flask)

---

[← Back to Home](Home.md)
