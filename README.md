# University Management System

A desktop-based University Management System developed using Python Tkinter and MySQL. The application provides a graphical interface for managing student records, hostel occupancy, faculty information, and academic data.

## Overview

This project demonstrates the practical implementation of Database Management System concepts through a Python-based desktop application connected to a MySQL database.

It integrates SQL operations with a graphical user interface to perform database operations and demonstrate the use of relational database features.

## Features

- **Student Management:** Register, view, refresh, and delete student records.
- **Hostel Management:** View hostel capacity, occupied seats, and available seats.
- **Faculty Directory:** Display faculty details, departments, salaries, and contact information.
- **Database Views:** Generate reports using predefined SQL views.
- **Stored Procedures:** Execute a department-wise student audit using a cursor.
- **Database Triggers:** Automatically update hostel occupancy and prevent enrollment when a hostel has no vacant seats.

## Technologies Used

- Python 3
- Tkinter
- MySQL
- MySQL Connector for Python
- SQL

## Database Concepts Implemented

- DDL and DML operations
- Primary and Foreign Keys
- Referential Integrity
- SQL Views
- Stored Procedures
- Cursors
- Triggers
- Aggregate Functions
- Joins

## Project Structure

```text
University-Management-System/
│
├── university_management_app.py
├── UniversityDB.sql
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/University-Management-System.git
```

### 2. Navigate to the project folder

```bash
cd University-Management-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the MySQL database

- Make sure MySQL Server is installed and running.
- Open MySQL Workbench or your MySQL command-line client.
- Execute the `UniversityDB.sql` script to create the database tables, views, stored procedure, and triggers.
- Configure your local database connection credentials in the Python application.

### 5. Run the application

```bash
python university_management_app.py
```

## Application Modules

| Module | Description |
|---|---|
| Student Management | Student registration and record deletion |
| Hostel Occupancy | Live hostel occupancy information |
| Faculty & Courses | Faculty directory and academic information |
| Views & Cursor Demo | SQL view reports and stored procedure execution |

## Purpose

This project was developed as part of a Database Management Systems academic project to demonstrate the integration of Python applications with relational databases and practical SQL concepts.

## Author

Nikhail Alex