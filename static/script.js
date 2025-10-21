// API Base URL
const API_URL = '';

// DOM Elements
const bookingForm = document.getElementById('bookingForm');
const courtSelect = document.getElementById('courtSelect');
const filterCourt = document.getElementById('filterCourt');
const filterButton = document.getElementById('filterButton');
const estimatedCost = document.getElementById('estimatedCost');
const toast = document.getElementById('toast');

// Initialize the application
document.addEventListener('DOMContentLoaded', () => {
    loadCourts();
    loadBookings();
    setupFormListeners();
    setMinDate();
});

// Set minimum date to today
function setMinDate() {
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('bookingDate').min = today;
}

// Setup form event listeners
function setupFormListeners() {
    // Calculate cost when time or court changes
    const courtInput = document.getElementById('courtSelect');
    const startTimeInput = document.getElementById('startTime');
    const endTimeInput = document.getElementById('endTime');
    const dateInput = document.getElementById('bookingDate');
    
    [courtInput, startTimeInput, endTimeInput].forEach(input => {
        input.addEventListener('change', checkAvailabilityAndCost);
    });
    
    // Form submission
    bookingForm.addEventListener('submit', handleBookingSubmit);
    
    // Form reset - clear estimated cost
    bookingForm.addEventListener('reset', () => {
        estimatedCost.textContent = '0.00';
        document.getElementById('costDisplay').style.display = 'block';
    });
    
    // Filter button event listener
    if (filterButton) {
        filterButton.addEventListener('click', loadBookings);
    }
}

// Load courts from API
async function loadCourts() {
    try {
        const response = await fetch(`${API_URL}/api/courts`);
        const data = await response.json();
        
        if (data.success) {
            displayCourts(data.courts);
            populateCourtSelects(data.courts);
        }
    } catch (error) {
        console.error('Error loading courts:', error);
        showToast('Failed to load courts', 'error');
    }
}

// Display courts in grid
function displayCourts(courts) {
    const courtsList = document.getElementById('courtsList');
    
    if (courts.length === 0) {
        courtsList.innerHTML = '<div class="empty-state"><h3>No courts available</h3></div>';
        return;
    }
    
    courtsList.innerHTML = courts.map(court => `
        <div class="court-card">
            <h3>${court.name}</h3>
            <p>${court.description}</p>
            <div class="court-price">$${court.hourly_rate}/hour</div>
        </div>
    `).join('');
}

// Populate court select dropdowns
function populateCourtSelects(courts) {
    const courtOptions = courts.map(court => 
        `<option value="${court.id}">${court.name} - $${court.hourly_rate}/hr</option>`
    ).join('');
    
    courtSelect.innerHTML = '<option value="">Select a court...</option>' + courtOptions;
    filterCourt.innerHTML = '<option value="">All Courts</option>' + courtOptions;
}

// Check availability and calculate cost
async function checkAvailabilityAndCost() {
    const courtId = document.getElementById('courtSelect').value;
    const date = document.getElementById('bookingDate').value;
    const startTime = document.getElementById('startTime').value;
    const endTime = document.getElementById('endTime').value;
    
    if (!courtId || !date || !startTime || !endTime) {
        estimatedCost.textContent = '0.00';
        return;
    }
    
    // Validate that end time is after start time
    if (startTime >= endTime) {
        showToast('End time must be after start time', 'error');
        estimatedCost.textContent = '0.00';
        return;
    }
    
    try {
        const params = new URLSearchParams({
            court_id: courtId,
            date: date,
            start_time: startTime,
            end_time: endTime
        });
        
        const response = await fetch(`${API_URL}/api/availability?${params}`);
        const data = await response.json();
        
        if (data.success && data.available) {
            estimatedCost.textContent = data.estimated_cost.toFixed(2);
            document.getElementById('costDisplay').style.display = 'block';
        } else if (data.success && !data.available) {
            // Show detailed conflict information
            const conflictMsg = data.message || 'This time slot is not available';
            showToast(conflictMsg, 'error');
            estimatedCost.textContent = '0.00';
            
            // Optionally show conflict details
            if (data.conflicts && data.conflicts.length > 0) {
                console.log('Conflicting bookings:', data.conflicts);
            }
        }
    } catch (error) {
        console.error('Error checking availability:', error);
        showToast('Error checking availability', 'error');
    }
}

// Handle booking form submission
async function handleBookingSubmit(e) {
    e.preventDefault();
    
    const formData = {
        court_id: parseInt(document.getElementById('courtSelect').value),
        customer_name: document.getElementById('customerName').value,
        customer_email: document.getElementById('customerEmail').value,
        customer_phone: document.getElementById('customerPhone').value,
        booking_date: document.getElementById('bookingDate').value,
        start_time: document.getElementById('startTime').value,
        end_time: document.getElementById('endTime').value
    };
    
    // Validate end time is after start time
    if (formData.start_time >= formData.end_time) {
        showToast('End time must be after start time', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/bookings`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast('Booking created successfully!', 'success');
            bookingForm.reset();
            estimatedCost.textContent = '0.00';
            loadBookings();
        } else {
            // Show detailed error message
            let errorMsg = data.error || 'Failed to create booking';
            
            // If there are conflicts, show them
            if (data.conflicts && data.conflicts.length > 0) {
                const conflict = data.conflicts[0];
                errorMsg = `⚠️ ${errorMsg}`;
            }
            
            showToast(errorMsg, 'error');
        }
    } catch (error) {
        console.error('Error creating booking:', error);
        showToast('Failed to create booking. Please try again.', 'error');
    }
}

// Load bookings from API
async function loadBookings() {
    const filterDate = document.getElementById('filterDate').value;
    const filterCourtId = document.getElementById('filterCourt').value;
    
    let url = `${API_URL}/api/bookings`;
    const params = new URLSearchParams();
    
    if (filterDate) params.append('date', filterDate);
    if (filterCourtId) params.append('court_id', filterCourtId);
    
    if (params.toString()) {
        url += '?' + params.toString();
    }
    
    try {
        const response = await fetch(url);
        const data = await response.json();
        
        if (data.success) {
            displayBookings(data.bookings);
        }
    } catch (error) {
        console.error('Error loading bookings:', error);
        showToast('Failed to load bookings', 'error');
    }
}

// Display bookings
function displayBookings(bookings) {
    const bookingsList = document.getElementById('bookingsList');
    
    if (bookings.length === 0) {
        bookingsList.innerHTML = `
            <div class="empty-state">
                <h3>No bookings found</h3>
                <p>Try adjusting your filters or make a new booking</p>
            </div>
        `;
        return;
    }
    
    bookingsList.innerHTML = bookings.map(booking => `
        <div class="booking-card">
            <div class="booking-info">
                <h4>${booking.customer_name}</h4>
                <p>📧 ${booking.customer_email} | 📱 ${booking.customer_phone}</p>
                <div class="booking-details">
                    <span class="booking-badge">🏸 ${booking.court_name}</span>
                    <span class="booking-badge">📅 ${formatDate(booking.booking_date)}</span>
                    <span class="booking-badge">🕐 ${booking.start_time} - ${booking.end_time}</span>
                </div>
            </div>
            <div>
                <div class="booking-cost">$${booking.total_cost.toFixed(2)}</div>
                <button onclick="cancelBooking(${booking.id})" class="btn btn-danger" style="margin-top: 0.5rem;">
                    Cancel
                </button>
            </div>
        </div>
    `).join('');
}

// Cancel booking
async function cancelBooking(bookingId) {
    if (!confirm('Are you sure you want to cancel this booking?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/bookings/${bookingId}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast('Booking cancelled successfully', 'success');
            loadBookings();
        } else {
            showToast(data.error || 'Failed to cancel booking', 'error');
        }
    } catch (error) {
        console.error('Error cancelling booking:', error);
        showToast('Failed to cancel booking', 'error');
    }
}

// Format date for display
function formatDate(dateString) {
    const date = new Date(dateString + 'T00:00:00');
    return date.toLocaleDateString('en-US', { 
        weekday: 'short', 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    });
}

// Show toast notification
function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type} show`;
    
    // Auto-hide after 5 seconds for errors, 3 seconds for success
    const duration = type === 'error' ? 5000 : 3000;
    
    setTimeout(() => {
        toast.className = 'toast';
    }, duration);
}
