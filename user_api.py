# User API - Get user information
# Author: Demo Team
# Date: January 2025

import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_user_by_id(user_id):
    """
    Get user information by ID
    This is a simple function to retrieve user data
    """
    # Connect to database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Get user from database
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    
    user = cursor.fetchone()
    conn.close()
    
    return user

@app.route('/api/user/<user_id>')
def user_endpoint(user_id):
    """
    API endpoint to get user by ID
    Example: GET /api/user/123
    """
    user = get_user_by_id(user_id)
    
    if user:
        return jsonify({
            'success': True,
            'user': {
                'id': user[0],
                'name': user[1],
                'email': user[2]
            }
        })
    else:
        return jsonify({
            'success': False,
            'error': 'User not found'
        }), 404

if __name__ == '__main__':
    app.run(debug=True)
```

---

## **PULL REQUEST DESCRIPTION**

When you create the pull request, use this description:
```
## Changes
- Added new endpoint to get user by ID
- Simple database query
- Returns user data in JSON format

## Testing
- Tested locally with sample data
- Works correctly for valid user IDs
- Returns 404 for invalid IDs

Ready for review!
