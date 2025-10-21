"""
Badminton Complex Booking System
A Flask-based web application for booking badminton court slots
"""

import sqlite3
from flask import Flask, request, jsonify, render_template
from datetime import datetime, timedelta
from functools import wraps
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Database initialization
def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect('badminton_bookings.db')
    cursor = conn.cursor()
    
    # Courts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            hourly_rate REAL NOT NULL,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    # Bookings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            court_id INTEGER NOT NULL,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            booking_date DATE NOT NULL,
            start_time TIME NOT NULL,
            end_time TIME NOT NULL,
            total_cost REAL NOT NULL,
            status TEXT DEFAULT 'confirmed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (court_id) REFERENCES courts(id)
        )
    ''')
    
    # Insert sample courts if table is empty
    cursor.execute('SELECT COUNT(*) FROM courts')
    if cursor.fetchone()[0] == 0:
        courts_data = [
            ('Court 1', 'Premium court with wooden flooring', 50.0, 1),
            ('Court 2', 'Standard court with synthetic flooring', 40.0, 1),
            ('Court 3', 'Standard court with synthetic flooring', 40.0, 1),
            ('Court 4', 'Economy court', 30.0, 1)
        ]
        cursor.executemany(
            'INSERT INTO courts (name, description, hourly_rate, is_active) VALUES (?, ?, ?, ?)',
            courts_data
        )
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# Database helper functions
def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('badminton_bookings.db')
    conn.row_factory = sqlite3.Row
    return conn

def validate_booking_data(data):
    """Validate booking data"""
    required_fields = ['court_id', 'customer_name', 'customer_email', 
                      'customer_phone', 'booking_date', 'start_time', 'end_time']
    
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"Missing required field: {field}"
    
    # Validate date format
    try:
        booking_date = datetime.strptime(data['booking_date'], '%Y-%m-%d').date()
        if booking_date < datetime.now().date():
            return False, "Booking date cannot be in the past"
    except ValueError:
        return False, "Invalid date format. Use YYYY-MM-DD"
    
    # Validate time format
    try:
        start_time = datetime.strptime(data['start_time'], '%H:%M').time()
        end_time = datetime.strptime(data['end_time'], '%H:%M').time()
        
        if start_time >= end_time:
            return False, "End time must be after start time"
    except ValueError:
        return False, "Invalid time format. Use HH:MM"
    
    return True, "Valid"

def check_court_availability(court_id, booking_date, start_time, end_time, booking_id=None):
    """Check if a court is available for the given time slot"""
    conn = get_db_connection()
    
    # Query to check for overlapping bookings
    # Two time periods overlap if:
    # 1. New booking starts before existing ends AND new booking ends after existing starts
    query = '''
        SELECT b.*, c.name as court_name FROM bookings b
        JOIN courts c ON b.court_id = c.id
        WHERE b.court_id = ? 
        AND b.booking_date = ? 
        AND b.status != 'cancelled'
        AND NOT (
            ? >= b.end_time OR ? <= b.start_time
        )
    '''
    
    params = [court_id, booking_date, start_time, end_time]
    
    if booking_id:
        query += ' AND b.id != ?'
        params.append(booking_id)
    
    cursor = conn.execute(query, params)
    conflicting_bookings = cursor.fetchall()
    conn.close()
    
    if len(conflicting_bookings) > 0:
        # Return detailed conflict information
        conflicts = []
        for booking in conflicting_bookings:
            conflicts.append({
                'customer': booking['customer_name'],
                'start_time': booking['start_time'],
                'end_time': booking['end_time'],
                'court_name': booking['court_name']
            })
        return False, conflicts
    
    return True, []

def calculate_cost(court_id, start_time, end_time):
    """Calculate booking cost based on duration and court rate"""
    conn = get_db_connection()
    court = conn.execute('SELECT hourly_rate FROM courts WHERE id = ?', (court_id,)).fetchone()
    conn.close()
    
    if not court:
        return 0
    
    start = datetime.strptime(start_time, '%H:%M')
    end = datetime.strptime(end_time, '%H:%M')
    duration_hours = (end - start).seconds / 3600
    
    return round(duration_hours * court['hourly_rate'], 2)

# Routes
@app.route('/')
def index():
    """Render the main booking page"""
    return render_template('index.html')

@app.route('/api/courts', methods=['GET'])
def get_courts():
    """Get all active courts"""
    conn = get_db_connection()
    courts = conn.execute('SELECT * FROM courts WHERE is_active = 1').fetchall()
    conn.close()
    
    return jsonify({
        'success': True,
        'courts': [dict(court) for court in courts]
    })

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    """Get all bookings or filter by date/court"""
    court_id = request.args.get('court_id')
    booking_date = request.args.get('date')
    
    conn = get_db_connection()
    
    query = '''
        SELECT b.*, c.name as court_name 
        FROM bookings b 
        JOIN courts c ON b.court_id = c.id 
        WHERE b.status != 'cancelled'
    '''
    params = []
    
    if court_id:
        query += ' AND b.court_id = ?'
        params.append(court_id)
    
    if booking_date:
        query += ' AND b.booking_date = ?'
        params.append(booking_date)
    
    query += ' ORDER BY b.booking_date, b.start_time'
    
    bookings = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify({
        'success': True,
        'bookings': [dict(booking) for booking in bookings]
    })

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create a new booking"""
    data = request.get_json()
    
    # Validate input
    is_valid, message = validate_booking_data(data)
    if not is_valid:
        return jsonify({'success': False, 'error': message}), 400
    
    # Check court availability
    is_available, conflicts = check_court_availability(
        data['court_id'], 
        data['booking_date'], 
        data['start_time'], 
        data['end_time']
    )
    
    if not is_available:
        # Build detailed error message
        conflict_details = conflicts[0] if conflicts else {}
        error_msg = f"Court is already booked from {conflict_details.get('start_time', '')} to {conflict_details.get('end_time', '')}."
        if conflict_details.get('customer'):
            error_msg += f" Please choose a different time slot."
        
        return jsonify({
            'success': False, 
            'error': error_msg,
            'conflicts': conflicts
        }), 409
    
    # Calculate cost
    total_cost = calculate_cost(data['court_id'], data['start_time'], data['end_time'])
    
    # Create booking
    conn = get_db_connection()
    try:
        cursor = conn.execute('''
            INSERT INTO bookings 
            (court_id, customer_name, customer_email, customer_phone, 
             booking_date, start_time, end_time, total_cost, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'confirmed')
        ''', (
            data['court_id'],
            data['customer_name'],
            data['customer_email'],
            data['customer_phone'],
            data['booking_date'],
            data['start_time'],
            data['end_time'],
            total_cost
        ))
        
        booking_id = cursor.lastrowid
        conn.commit()
        
        # Get the created booking
        booking = conn.execute('SELECT * FROM bookings WHERE id = ?', (booking_id,)).fetchone()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Booking created successfully',
            'booking': dict(booking)
        }), 201
        
    except sqlite3.Error as e:
        conn.close()
        return jsonify({'success': False, 'error': f'Database error: {str(e)}'}), 500

@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def cancel_booking(booking_id):
    """Cancel a booking"""
    conn = get_db_connection()
    
    # Check if booking exists
    booking = conn.execute('SELECT * FROM bookings WHERE id = ?', (booking_id,)).fetchone()
    
    if not booking:
        conn.close()
        return jsonify({'success': False, 'error': 'Booking not found'}), 404
    
    # Update status to cancelled
    conn.execute('UPDATE bookings SET status = ? WHERE id = ?', ('cancelled', booking_id))
    conn.commit()
    conn.close()
    
    return jsonify({
        'success': True,
        'message': 'Booking cancelled successfully'
    })

@app.route('/api/availability', methods=['GET'])
def check_availability():
    """Check availability for a specific court, date and time"""
    court_id = request.args.get('court_id', type=int)
    booking_date = request.args.get('date')
    start_time = request.args.get('start_time')
    end_time = request.args.get('end_time')
    
    if not all([court_id, booking_date, start_time, end_time]):
        return jsonify({
            'success': False, 
            'error': 'Missing required parameters'
        }), 400
    
    is_available, conflicts = check_court_availability(court_id, booking_date, start_time, end_time)
    
    if is_available:
        cost = calculate_cost(court_id, start_time, end_time)
        return jsonify({
            'success': True,
            'available': True,
            'estimated_cost': cost
        })
    else:
        conflict_details = conflicts[0] if conflicts else {}
        return jsonify({
            'success': True,
            'available': False,
            'message': f"Not available. Already booked from {conflict_details.get('start_time', '')} to {conflict_details.get('end_time', '')}.",
            'conflicts': conflicts
        })

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run the application
    app.run(debug=False, host='127.0.0.1', port=5000)
