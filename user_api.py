# User API - Get user information
# Author: Demo Team
# Date: January 2025

import sqlite3
from flask import Flask, request, jsonify
from functools import wraps
import re

app = Flask(__name__)

# Simple API key validation (In production, use proper authentication like JWT)
API_KEY = "your-secret-api-key-here"  # Should be stored in environment variables

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if api_key != API_KEY:
            return jsonify({'success': False, 'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated_function

def get_user_by_id(user_id):
    """
    Get user information by ID
    This is a simple function to retrieve user data
    
    Args:
        user_id: Integer user ID (validated before calling)
    
    Returns:
        User tuple or None if not found
    """
    conn = None
    try:
        # Connect to database
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        
        # FIXED: Use parameterized query to prevent SQL injection
        query = "SELECT * FROM users WHERE id = ?"
        cursor.execute(query, (user_id,))
        
        user = cursor.fetchone()
        return user
    except sqlite3.Error as e:
        # Log the error in production
        print(f"Database error: {e}")
        return None
    finally:
        # Ensure connection is always closed
        if conn:
            conn.close()

@app.route('/api/user/<user_id>')
@require_api_key
def user_endpoint(user_id):
    """
    API endpoint to get user by ID
    Example: GET /api/user/123
    Requires X-API-Key header for authentication
    """
    # FIXED: Validate input - ensure user_id is a positive integer
    if not user_id.isdigit():
        return jsonify({
            'success': False,
            'error': 'Invalid user ID format. Must be a positive integer.'
        }), 400
    
    # Convert to integer after validation
    try:
        user_id_int = int(user_id)
        if user_id_int <= 0:
            return jsonify({
                'success': False,
                'error': 'Invalid user ID. Must be a positive integer.'
            }), 400
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Invalid user ID format.'
        }), 400
    
    user = get_user_by_id(user_id_int)
    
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
    # FIXED: Disable debug mode in production
    # Set debug=False for production deployment
    # Consider using environment variables: debug=os.getenv('FLASK_DEBUG', 'False') == 'True'
    app.run(debug=False, host='127.0.0.1', port=5000)
