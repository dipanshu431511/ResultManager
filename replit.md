# Result Management System

## Overview
A comprehensive result management application for academic institutes where:
- **Students** can view their exam results
- **Teachers** can upload and manage student results
- **Admins** can manage schools, users, and overall system

## Features
- Multi-language support (Hindi, English, Marathi, Gujarati)
- Role-based access control (Admin, Teacher, Student)
- School management with unique codes
- Result upload and viewing
- Secure authentication system

## Tech Stack
- Backend: Flask + PostgreSQL
- Database: PostgreSQL (Replit Database)
- Authentication: Flask-Login
- Styling: Custom CSS with gradient design

## Database Schema
- **Schools**: Stores school information
- **Users**: Stores all users (admin, teachers, students)
- **Results**: Stores exam results

## Default Login
- Username: `admin`
- Password: `admin123`

## Recent Changes (Latest: October 24, 2025)
- **Security Enhancements**: 
  - Prevented privilege escalation (only admins can create admin accounts)
  - Protected init_db endpoint with authentication
  - Added server-side self-deletion prevention
  - Added cross-school authorization checks for teachers
- **Full CRUD Operations**:
  - Delete functionality for schools, users, and results
  - Comprehensive authorization checks
  - Confirmation dialogs for destructive operations
- Initial setup with complete CRUD functionality
- Multi-language translation system implemented
- Beautiful gradient UI design
- Role-based dashboards created

## Project Architecture
```
/
├── main.py              # Flask application with routes
├── models.py            # Database models
├── templates/           # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── schools.html
│   ├── users.html
│   ├── upload_result.html
│   └── view_results.html
├── static/
│   ├── css/style.css   # Styling
│   └── js/script.js    # JavaScript
└── replit.md           # This file
```

## User Preferences
- Language: Hindi (default)
- Design: Modern gradient purple theme
- Accessibility: Multi-language support for Indian users
