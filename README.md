# Clinic Management System

An offline desktop application developed with Python and Tkinter to manage clinic operations, patient records, medical departments, and financial reports.

## Overview

Clinic Management System is a desktop application designed to simplify daily clinic operations and help receptionists manage patient information and medical services through a graphical interface.

The application operates completely offline and uses CSV files for local data storage.

## Features

### Authentication
- Receptionist login system.
- Username and password verification.
- Login attempt limitation.
- Temporary account lockout.
- Password hashing.

### Medical Departments
- Sonography management.
- OPG management.
- Mammography management.

### Patient Management
- Register new patients.
- Search patient records.
- Edit existing records.
- Delete patient records.
- Input validation and error handling.

### Financial Management
- Financial reports.
- Doctor and clinic revenue distribution.
- Cash and card payment management.

### Data Management
- Local CSV storage.
- Excel export.
- Offline operation.

### User Interface
- Tkinter and ttk interface.
- Custom interface components.
- Jalali calendar and date/time support.
- Built-in help sections.

## Technologies

- Python
- Tkinter / ttk
- CSV
- OpenPyXL
- Jdatetime
- Hashlib

## Installation

### Requirements

- Python 3.x
- Windows (recommended)

### Setup

Clone the repository:

```bash
git clone https://github.com/hasanzadefaez-glitch/clinic-management-system.git
```

Navigate to the project directory:

```bash
cd clinic-management-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python codes/first_page.py
```

## Project Structure

```text
clinic-management-system/
├── codes/
│   ├── database/
│   ├── photos/
│   ├── *.py
│   └── first_page.spec
├── README.md
├── LICENSE
├── .gitignore
└── requirements.txt
```

## Privacy and Security

- The application does not require an internet connection.
- Data is stored locally.
- No real patient information should be included in this repository.

**Important:** This repository is intended for software development and demonstration. Use fictional patient data when testing or demonstrating the application.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

Developed with Python.