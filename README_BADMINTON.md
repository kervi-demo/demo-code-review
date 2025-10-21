# 🏸 Badminton Complex Booking System

A modern, full-featured web application for booking badminton court slots online.

## Features

✅ **Court Management**
- Display available courts with pricing
- Multiple court types (Premium, Standard, Economy)
- Real-time availability checking

✅ **Booking System**
- Easy-to-use booking form
- Date and time slot selection
- Real-time cost calculation
- Conflict prevention (no double bookings)
- Booking confirmation

✅ **Customer Management**
- Customer information collection
- Email and phone validation
- Booking history display

✅ **Administrative Features**
- View all bookings
- Filter by date and court
- Cancel bookings
- Booking status tracking

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Responsive, modern UI

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python badminton_booking.py
   ```

3. **Access the Website**
   - Open your browser and go to: `http://127.0.0.1:5000`

## Database Schema

### Courts Table
- `id`: Primary key
- `name`: Court name
- `description`: Court description
- `hourly_rate`: Price per hour
- `is_active`: Active status

### Bookings Table
- `id`: Primary key
- `court_id`: Foreign key to courts
- `customer_name`: Customer's full name
- `customer_email`: Customer's email
- `customer_phone`: Customer's phone number
- `booking_date`: Date of booking
- `start_time`: Start time
- `end_time`: End time
- `total_cost`: Calculated cost
- `status`: Booking status (confirmed/cancelled)
- `created_at`: Timestamp

## API Endpoints

### Get All Courts
```
GET /api/courts
```
Returns list of all active courts.

### Get Bookings
```
GET /api/bookings?court_id={id}&date={date}
```
Returns bookings with optional filtering.

### Create Booking
```
POST /api/bookings
Content-Type: application/json

{
  "court_id": 1,
  "customer_name": "John Doe",
  "customer_email": "john@example.com",
  "customer_phone": "555-1234",
  "booking_date": "2025-10-25",
  "start_time": "14:00",
  "end_time": "16:00"
}
```

### Cancel Booking
```
DELETE /api/bookings/{booking_id}
```

### Check Availability
```
GET /api/availability?court_id={id}&date={date}&start_time={time}&end_time={time}
```

## Features in Detail

### Real-time Availability
- Checks for conflicting bookings before confirmation
- Prevents double bookings
- Shows estimated cost before booking

### Responsive Design
- Mobile-friendly interface
- Works on tablets and desktops
- Touch-friendly controls

### User Experience
- Toast notifications for actions
- Form validation
- Loading states
- Empty states with helpful messages

## Default Courts

The system comes pre-configured with 4 courts:

1. **Court 1** - Premium court with wooden flooring - $50/hour
2. **Court 2** - Standard court with synthetic flooring - $40/hour
3. **Court 3** - Standard court with synthetic flooring - $40/hour
4. **Court 4** - Economy court - $30/hour

## Customization

### Adding New Courts

Edit the `init_db()` function in `badminton_booking.py`:

```python
courts_data = [
    ('Court 5', 'VIP court description', 60.0, 1),
]
```

### Changing Operating Hours

You can add validation in the booking endpoint to restrict hours:

```python
# Example: Only allow bookings between 8 AM and 10 PM
if start_time.hour < 8 or end_time.hour > 22:
    return jsonify({'error': 'Bookings only available 8 AM - 10 PM'}), 400
```

### Styling

Modify `static/style.css` to change colors, fonts, and layout:

```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

## Security Considerations

⚠️ **This is a demo application. For production use:**

1. Add user authentication
2. Implement proper API authentication
3. Add rate limiting
4. Use HTTPS
5. Validate all inputs server-side
6. Use environment variables for configuration
7. Implement proper error logging
8. Add CSRF protection
9. Use a production database (PostgreSQL, MySQL)
10. Deploy with a production WSGI server (Gunicorn, uWSGI)

## Troubleshooting

### Database Issues
If the database gets corrupted, delete `badminton_bookings.db` and restart the application. It will recreate the database automatically.

### Port Already in Use
If port 5000 is in use, change it in `badminton_booking.py`:
```python
app.run(debug=False, host='127.0.0.1', port=5001)
```

### Flask Not Installed
```bash
pip install flask
```

## Future Enhancements

- [ ] User authentication and accounts
- [ ] Payment integration
- [ ] Email confirmations
- [ ] SMS notifications
- [ ] Recurring bookings
- [ ] Admin dashboard
- [ ] Booking reports and analytics
- [ ] Customer reviews and ratings
- [ ] Equipment rental
- [ ] Membership packages

## License

This is a demonstration project. Feel free to use and modify as needed.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Refer to Flask documentation

## Screenshots

### Home Page
- Modern, responsive design
- Court showcase
- Booking form

### Booking Management
- View all bookings
- Filter by date and court
- Cancel bookings with confirmation

---

**Built with ❤️ for badminton enthusiasts**
