# Security Guide

This guide explains the security features implemented in the demo-code-review project and best practices for secure deployment.

## 🔒 Security Features

### 1. SQL Injection Prevention

**Problem:** Direct string formatting in SQL queries allows attackers to inject malicious SQL code.

**Solution:** We use parameterized queries with placeholders.

❌ **Vulnerable Code:**
```python
query = f"SELECT * FROM users WHERE id = {user_id}"
cursor.execute(query)
```

✅ **Secure Code:**
```python
query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_id,))
```

**Why it works:** The database driver properly escapes the parameter, preventing SQL injection attacks.

### 2. API Authentication

**Implementation:** API key authentication using custom decorator.

```python
@require_api_key
def user_endpoint(user_id):
    # Endpoint code
```

**How it works:**
- Client sends API key in `X-API-Key` header
- Decorator validates the key before processing the request
- Returns 401 Unauthorized if key is missing or invalid

**Production Recommendations:**
- Use environment variables for API keys
- Implement JWT tokens for more robust authentication
- Add OAuth2 for third-party integrations
- Use HTTPS to encrypt API keys in transit

### 3. Input Validation

**Validation Rules:**
- User ID must be a digit string
- User ID must be a positive integer
- User ID must be greater than 0

```python
if not user_id.isdigit():
    return jsonify({'success': False, 'error': 'Invalid user ID format'}), 400

user_id_int = int(user_id)
if user_id_int <= 0:
    return jsonify({'success': False, 'error': 'Invalid user ID'}), 400
```

**Benefits:**
- Prevents unexpected behavior
- Reduces attack surface
- Provides clear error messages

### 4. Proper Error Handling

**Database Connection Management:**
```python
conn = None
try:
    conn = sqlite3.connect('users.db')
    # Database operations
except sqlite3.Error as e:
    print(f"Database error: {e}")
    return None
finally:
    if conn:
        conn.close()
```

**Benefits:**
- Prevents connection leaks
- Handles errors gracefully
- Ensures resources are cleaned up

### 5. Production-Safe Configuration

```python
app.run(debug=False, host='127.0.0.1', port=5000)
```

**Why debug=False:**
- Prevents exposure of sensitive stack traces
- Disables interactive debugger
- Prevents remote code execution vulnerabilities

**Why host='127.0.0.1':**
- Restricts access to localhost only
- In production, use a proper WSGI server (gunicorn, uWSGI)

## 🛡️ Security Best Practices

### For Development

1. **Never commit secrets to version control**
   ```bash
   # Add to .gitignore
   .env
   *.db
   config.py
   ```

2. **Use environment variables**
   ```python
   import os
   API_KEY = os.getenv('API_KEY', 'default-key-for-dev')
   ```

3. **Keep dependencies updated**
   ```bash
   pip list --outdated
   pip install --upgrade flask
   ```

### For Production

1. **Use HTTPS**
   - Obtain SSL/TLS certificates
   - Use Let's Encrypt for free certificates
   - Enforce HTTPS redirects

2. **Use a Production WSGI Server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 user_api:app
   ```

3. **Implement Rate Limiting**
   ```python
   from flask_limiter import Limiter
   
   limiter = Limiter(app, key_func=lambda: request.headers.get('X-API-Key'))
   
   @app.route('/api/user/<user_id>')
   @limiter.limit("100 per hour")
   def user_endpoint(user_id):
       # ...
   ```

4. **Add Logging and Monitoring**
   ```python
   import logging
   
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   
   logger.info(f"API request for user {user_id}")
   ```

5. **Use Database Connection Pooling**
   ```python
   from sqlalchemy import create_engine, pool
   
   engine = create_engine('sqlite:///users.db',
                         poolclass=pool.QueuePool,
                         pool_size=10)
   ```

6. **Implement CORS Properly**
   ```python
   from flask_cors import CORS
   
   CORS(app, resources={r"/api/*": {"origins": "https://yourdomain.com"}})
   ```

## 🔍 Security Checklist

Before deploying to production:

- [ ] Debug mode is disabled
- [ ] API keys stored in environment variables
- [ ] HTTPS is enforced
- [ ] Using production WSGI server
- [ ] Rate limiting is implemented
- [ ] Logging is configured
- [ ] Database credentials are secure
- [ ] CORS is properly configured
- [ ] Input validation is comprehensive
- [ ] Error messages don't expose sensitive info
- [ ] Dependencies are up to date
- [ ] Security headers are set (CSP, HSTS, etc.)

## 🚨 Vulnerability Reporting

If you discover a security vulnerability:

1. **Do NOT** create a public GitHub issue
2. Email security concerns to the project maintainers
3. Provide detailed information about the vulnerability
4. Allow time for the issue to be patched before public disclosure

## 📚 Additional Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/latest/security/)
- [Python Security Guidelines](https://python.readthedocs.io/en/stable/library/security_warnings.html)
- [SQLite Security](https://www.sqlite.org/security.html)

---

[← Back to Home](Home.md) | [Next: Development Guide →](Development-Guide.md)
