# Student Portal - Frontend Application

A simple and interactive Student Portal frontend application built with Python and Tkinter. This application provides a modern user interface for students to access their academic information, view profiles, and manage course information.

## Features

- **Login Screen**: Secure login interface with username and password authentication
- **Student Dashboard**: Overview of student statistics and quick navigation
- **Profile Display**: Comprehensive student profile with personal and academic information
- **Course Information**: Detailed view of enrolled courses with schedules, instructors, and grades

## Requirements

- Python 3.6 or higher
- Tkinter (included with Python standard library)

## Installation

1. Clone or download this repository
2. Ensure Python 3.6+ is installed on your system
3. No additional packages are required - Tkinter comes with Python

## Usage

Run the application using:

```bash
python student_portal.py
```

## Demo Credentials

The application includes mock credentials for demonstration:

- Username: `student` | Password: `password`
- Username: `admin` | Password: `admin123`
- Username: `john` | Password: `pass123`

## Application Structure

```
student_portal.py      # Main application entry point
login_screen.py        # Login interface module
dashboard.py           # Dashboard screen module
profile_screen.py      # Profile display module
courses_screen.py      # Course information module
```

## Features Overview

### Login Screen
- Clean, modern design
- Username and password fields
- Enter key support for quick login
- Error handling for invalid credentials

### Dashboard
- Welcome message with student name
- Quick statistics cards (Student ID, GPA, Year)
- Navigation buttons to access Profile and Courses
- Logout functionality

### Profile Screen
- Student avatar (initial-based)
- Complete personal information display
- Academic details including major, year, and GPA
- Easy navigation back to dashboard

### Courses Screen
- Summary of total courses and credits
- Detailed course cards with:
  - Course code and name
  - Instructor information
  - Credit hours
  - Schedule and room details
  - Current grades
- Scrollable interface for multiple courses

## Design Highlights

- Modern, clean UI with a professional color scheme
- Consistent navigation throughout the application
- Responsive layout that adapts to window size
- Interactive elements with hover effects
- Color-coded sections for better visual organization

## Notes

- This is a frontend-only application with no database integration
- All data is mock/demo data for demonstration purposes
- The application focuses on UI/UX design and user interaction
- No backend services or API calls are implemented

## Future Enhancements

Potential features that could be added:
- Database integration for persistent data storage
- Backend API for real authentication
- Course registration functionality
- Grade calculator
- Academic calendar integration
- Notifications and announcements

## License

This project is provided as-is for educational and demonstration purposes.

