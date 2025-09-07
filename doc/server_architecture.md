# Server Architecture

## Overview
The server is a Python-based backend application using Flask 2.3+ web framework. It provides a RESTful API for a healthcare service platform targeted at home medical care professionals. The system uses MySQL 8.0+ as its database with SQLAlchemy as the ORM.

## Directory Structure
```
server/
├── app/                 # Main application directory
│   ├── __init__.py      # Package initializer
│   ├── config/          # Configuration files
│   ├── models/          # Data models
│   ├── services/        # Business logic layer
│   ├── utils/           # Utility functions
│   └── views/           # API endpoints/controllers
├── instance/            # Database instance files
├── migrations/          # Database migration scripts
├── testing/             # Testing utilities
├── tests/               # Unit and integration tests
├── docs/                # Documentation files
├── .git/                # Git repository
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python dependencies
├── run.py               # Application entry point
├── init_db.py           # Database initialization script
├── README.md            # Project documentation
└── CLAUDE.md            # Claude Code documentation
```

## Technology Stack
- **Web Framework**: Flask 2.3+
- **Database**: MySQL 8.0+
- **ORM**: SQLAlchemy
- **Authentication**: Flask-JWT-Extended
- **Caching**: Redis
- **Message Queue**: Celery + Redis
- **Deployment**: Docker + Docker Compose

## Core Components

### Models
Data models representing the application entities:
- `appointment.py` - Appointment scheduling data
- `health_record.py` - Patient health records
- `hospital.py` - Hospital/clinic information
- `patient.py` - Patient information
- `user.py` - User authentication and profiles

### Services
Business logic layer that handles operations:
- `appointment_service.py` - Appointment management
- `hospital_service.py` - Hospital-related operations
- `patient_service.py` - Patient management

### Views (API Endpoints)
API controllers that handle HTTP requests:
- `appointment.py` - Appointment-related endpoints
- `auth.py` - Authentication endpoints
- `health.py` - Health check endpoints
- `hospital.py` - Hospital-related endpoints
- `patient.py` - Patient-related endpoints

## Key Features
1. **Patient and Family Management** - Multi-person family profiles with relationship mapping and unified address management
2. **Flexible Appointment Scheduling** - Time adjustment capabilities, handling for users who are away, and status tracking
3. **Service Package Management** - Subscription-based packages with status management, refund processing, and contract management
4. **Staff Management** - Personnel management with leave/transfer handling, qualification management, and training records
5. **Risk Control** - Evidence preservation with multimedia records, GPS location verification, digital signatures, and dispute resolution
6. **Medical Collaboration Platform** - Doctor communication system with secure health information sharing and remote consultation
7. **Hospital Appointment System** - Integration with partner hospitals for booking appointments with doctors
8. **RESTful API design with JWT authentication**

### Core User Roles
- **Recorder (护理人员)**: Frontline care staff responsible for home visits and data recording
- **Super Administrator (超级管理员)**: System managers responsible for personnel management and task allocation
- **Doctor (医生)**: Medical professionals providing consultation and treatment support

### Typical Workflow
1. Recorders check scheduled visits at the start of their day
2. They visit patients' homes according to appointment times
3. During visits, they record health data with evidence collection (photos, audio, GPS location)
4. Health data is shared with doctors for medical orders
5. Hospital appointments can be made for patients as needed
6. All activities are tracked with evidence preservation for risk control

## Development & Deployment

### Environment Requirements
- **Operating System**: Linux/Windows/macOS
- **Python**: 3.9+
- **Database**: MySQL 8.0+ or SQLite (development)
- **Optional Components**: Redis (for caching and session storage)

### Project Structure
```
server/
├── app/                 # Flask application core code
│   ├── __init__.py      # Application initialization
│   ├── config.py        # Configuration files
│   ├── models/          # Database models
│   ├── views/           # API views/endpoints
│   ├── services/        # Business logic layer
│   └── utils/           # Utilities and decorators
├── instance/            # Database instance files
├── migrations/          # Database migration scripts
├── testing/             # Testing utilities
├── tests/               # Unit and integration tests
├── docs/                # Documentation files
├── uploads/             # File upload directory
├── extensions.py        # Flask extensions initialization
├── run.py               # Application entry point
├── init_db.py           # Database initialization script
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose configuration
├── README.md            # Project documentation
└── CLAUDE.md            # Claude Code documentation
```

### Development Setup
1. Clone the project repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Initialize the database: `flask init_db`
6. Insert initial data: `python final_init.py`
7. Start the development server: `python run.py`

### Code Standards
- Follow PEP 8 code standards
- Use 4 spaces for indentation
- Line length should not exceed 79 characters
- Import statements should be grouped and sorted
- Class names use CamelCase
- Function and variable names use snake_case
- Constants use UPPER_SNAKE_CASE
- Private attributes use underscore prefix

### Adding New Features
1. **Create New Model**: Add model files in `app/models/` directory
2. **Create New Service**: Add business logic in `app/services/` directory
3. **Create New API View**: Add endpoints in `app/views/` directory
4. **Register Blueprint**: Register new blueprints in `app/__init__.py`

### Database Migrations
1. Initialize migrations: `flask db init`
2. Create migration script: `flask db migrate -m "Description"`
3. Execute migration: `flask db upgrade`

### Testing
- Unit tests in the `tests/` directory
- API tests for endpoint validation
- Run all tests: `python -m unittest discover tests/`
- Run specific tests: `python -m unittest tests.test_module`

### Deployment Options
1. **Docker Deployment** (Recommended):
   - Build Docker image: `docker-compose build`
   - Start all services: `docker-compose up -d`

2. **Manual Deployment**:
   - Install system dependencies
   - Configure MySQL database
   - Deploy application code
   - Configure Gunicorn for production
   - Set up Nginx as reverse proxy

### Environment Variables
Key environment variables for production:
- `DATABASE_URL`: Database connection string
- `JWT_SECRET_KEY`: JWT secret key
- `REDIS_URL`: Redis connection string
- `UPLOAD_FOLDER`: File upload path
- `FLASK_ENV`: Environment setting (production/development)

## API Endpoints
- Authentication: `/api/v1/auth/login`, `/api/v1/auth/refresh`
- Patient Management: `/api/v1/families`, `/api/v1/families/{family_id}`
- Appointment Management: `/api/v1/appointments/today`
- Health Records: `/api/v1/health-records`
- Hospital Management: `/api/v1/hospitals`, `/api/v1/hospital-appointments`

## Database Design

### Core Tables

#### User & Role Management
1. **users** - Stores basic information for all system users (recorders, doctors, admins)
2. **recorders** - Detailed professional information for recorder staff
3. **doctors** - Professional information for doctors

#### Patient & Family Management
4. **families** - Basic information about patient families
5. **patients** - Specific information about each patient in a family

#### Service Package Management
6. **service_packages** - Definition of available service package types
7. **patient_subscriptions** - Records of patient package subscriptions

#### Appointment & Visit Management
8. **appointments** - Home service appointment information
9. **health_records** - Health records from each home visit

#### Medical Collaboration
10. **medical_orders** - Doctor's medical orders for patients

#### Hospital Integration
11. **partner_hospitals** - Information about partner hospitals
12. **hospital_departments** - Hospital department information
13. **hospital_doctors** - Hospital doctor information
14. **hospital_appointments** - Hospital appointment information

### Database Schema Details

#### Users Table (users)
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- username (VARCHAR(50), UNIQUE, NOT NULL)
- phone (VARCHAR(20), UNIQUE, NOT NULL)
- password_hash (VARCHAR(255), NOT NULL)
- role (ENUM('recorder', 'admin', 'doctor'), NOT NULL)
- name (VARCHAR(100), NOT NULL)
- avatar (VARCHAR(255), NULL)
- status (ENUM('active', 'inactive', 'suspended'), DEFAULT 'active')
- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
- updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)
- last_login (TIMESTAMP, NULL)

#### Patients Table (patients)
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- family_id (INT, NOT NULL, FOREIGN KEY to families.id)
- name (VARCHAR(100), NOT NULL)
- gender (ENUM('male', 'female'), NOT NULL)
- birth_date (DATE, NOT NULL)
- id_card (VARCHAR(18), NULL)
- phone (VARCHAR(20), NULL)
- relationship_to_head (VARCHAR(20), NOT NULL)
- medical_history (TEXT, NULL)
- allergies (TEXT, NULL)
- current_medications (TEXT, NULL)
- service_preferences (TEXT, NULL)
- is_active (BOOLEAN, DEFAULT TRUE)
- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
- updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)

#### Appointments Table (appointments)
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- patient_id (INT, NOT NULL, FOREIGN KEY to patients.id)
- recorder_id (INT, NOT NULL, FOREIGN KEY to recorders.id)
- scheduled_date (DATE, NOT NULL)
- scheduled_time (TIME, NOT NULL)
- appointment_type (ENUM('regular', 'makeup', 'emergency'), DEFAULT 'regular')
- status (ENUM('scheduled', 'confirmed', 'completed', 'cancelled', 'rescheduled'), DEFAULT 'scheduled')
- notes (TEXT, NULL)
- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
- updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)

#### Health Records Table (health_records)
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- patient_id (INT, NOT NULL, FOREIGN KEY to patients.id)
- recorder_id (INT, NOT NULL, FOREIGN KEY to recorders.id)
- appointment_id (INT, NULL, FOREIGN KEY to appointments.id)
- visit_date (DATE, NOT NULL)
- visit_time (TIME, NOT NULL)
- location_lat (DECIMAL(10,8), NULL)
- location_lng (DECIMAL(11,8), NULL)
- location_address (TEXT, NULL)
- vital_signs (TEXT, NULL)
- symptoms (TEXT, NULL)
- notes (TEXT, NULL)
- audio_file (VARCHAR(255), NULL)
- photos (TEXT, NULL)
- patient_signature (VARCHAR(255), NULL)
- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)

### Table Relationships
The database follows a well-defined relational structure with foreign key constraints to maintain data integrity:
- Users have a one-to-one relationship with either Recorders or Doctors
- Families have a one-to-many relationship with Patients
- Patients have one-to-many relationships with Appointments, Health Records, and Medical Orders
- Recorders have one-to-many relationships with Appointments and Health Records
- Appointments have a one-to-one relationship with Health Records
- Partner Hospitals have one-to-many relationships with Departments, Doctors, and Hospital Appointments
- Hospital Departments have one-to-many relationships with Doctors and Hospital Appointments
- Hospital Doctors have one-to-many relationships with Hospital Appointments

### Index Optimization
Recommended indexes for performance:
1. patients.family_id
2. health_records.patient_id and health_records.visit_date (composite)
3. appointments.recorder_id and appointments.scheduled_date (composite)
4. patient_subscriptions.status and patient_subscriptions.end_date (composite)
5. users.username and users.phone (unique)