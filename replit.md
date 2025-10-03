# User Management System

## Overview
Simple Python application with SQLite database for user management, authentication, and role-based access control.

## Recent Changes
- 2025-10-02: Initial project setup
  - Created SQLite database with users table (username, password_hash, role)
  - Implemented SHA-256 password hashing
  - Added user registration, authentication, and role verification functions
  - Created example demonstrations

## Project Architecture
- `main.py`: Main application file containing:
  - Database initialization and connection management
  - User registration with role assignment (admin/user)
  - User authentication with password verification
  - Role checking functionality
  - Example usage demonstrations
- `users.db`: SQLite database (auto-created on first run)
- `.gitignore`: Python and SQLite ignore patterns

## Features
- User registration with username, password, and role (admin or user)
- SHA-256 password hashing for security
- User authentication by username and password
- Role verification for access control
- Duplicate username prevention
- Error handling for invalid credentials

## Technical Stack
- Python 3.11
- SQLite3 (built-in)
- hashlib for SHA-256 hashing
