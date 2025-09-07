# Overall System Architecture

## Overview
The system consists of a client-server architecture with a Python Flask backend and a Next.js frontend. The two components communicate through a RESTful API. The system is designed for home medical care professionals to manage patients, appointments, and health records.

## Architecture Diagram
```
┌─────────────────────────────────┐
│           Frontend              │
│      (Next.js 15.2.4/React 19)  │
├─────────────────────────────────┤
│  Pages & Routing                │
│  - Login, Patients, Payments    │
│  - Profile, Records, Schedule   │
├─────────────────────────────────┤
│  UI Components                  │
│  - Reusable, Modular Components │
│  - WeChat-specific UI           │
├─────────────────────────────────┤
│  State Management & Hooks       │
│  - Custom React Hooks           │
│  - Authentication Context       │
└─────────┬───────────────────────┘
          │ HTTP/REST API
          ▼
┌─────────┴───────────────────────┐
│           Backend               │
│        (Python/Flask 2.3+)      │
├─────────────────────────────────┤
│  API Endpoints (Views)          │
│  - Authentication               │
│  - Patient Management           │
│  - Appointment Scheduling       │
│  - Health Records               │
│  - Hospital Management          │
├─────────────────────────────────┤
│  Business Logic (Services)      │
│  - Patient Service              │
│  - Appointment Service          │
│  - Hospital Service             │
├─────────────────────────────────┤
│  Data Layer (Models)            │
│  - Patient Model                │
│  - User Model                   │
│  - Appointment Model            │
│  - Health Record Model          │
│  - Hospital Model               │
└─────────────────────────────────┘
```

## Data Flow
1. **Frontend** - User interacts with React components
2. **API Calls** - Components make HTTP requests to backend endpoints
3. **Views** - Backend controllers receive and validate requests
4. **Services** - Business logic is processed
5. **Models** - Data is retrieved/modified in the database
6. **Response** - Data is returned to frontend components
7. **UI Update** - Components update to reflect new data

## Technology Stack

### Backend (server/)
- **Language**: Python 3.9+
- **Framework**: Flask 2.3+
- **Database**: MySQL 8.0+
- **ORM**: SQLAlchemy
- **Authentication**: Flask-JWT-Extended
- **Caching**: Redis
- **Message Queue**: Celery + Redis
- **Deployment**: Docker + Docker Compose
- **Architecture**: MVC-like with Services layer

### Frontend (client/)
- **Framework**: Next.js 15.2.4 (React 19)
- **Language**: TypeScript
- **Styling**: Tailwind CSS with PostCSS
- **UI Components**: Radix UI, shadcn/ui components
- **State Management**: React Context API
- **Form Handling**: React Hook Form with Zod validation
- **Build Tool**: Webpack (via Next.js)
- **Package Manager**: npm

## Key Features
1. **Patient and Family Management** - Complete patient and family information system with multi-person family profiles
2. **Flexible Appointment Scheduling** - Calendar-based scheduling with rescheduling capabilities and handling for users who are away
3. **Service Package Management** - Subscription-based service packages with status tracking and contract management
4. **Staff Management** - Personnel management with leave/transfer handling and qualification management
5. **Risk Control** - Evidence preservation with multimedia records, GPS location, and digital signatures
6. **Medical Collaboration** - Platform for healthcare professional collaboration with doctors
7. **Hospital Appointment System** - Integration with partner hospitals for booking appointments
8. **WeChat Integration** - Mobile-specific features for WeChat users

### Core User Roles
- **Recorder (护理人员)**: Frontline care staff responsible for home visits and data recording
- **Super Administrator (超级管理员)**: System managers responsible for personnel management and task allocation
- **Doctor (医生)**: Medical professionals providing consultation and treatment support

### Typical Workflow
1. Recorders start their day by checking scheduled visits in the app
2. They visit patients' homes according to appointment times
3. During visits, they record health data with audio recording and other evidence collection
4. Health data is shared with doctors for medical orders
5. Hospital appointments can be made for patients as needed
6. All activities are tracked with evidence preservation for risk control

## Development & Deployment

### Version Control
- **Git**: Distributed version control system
- **Branching Strategy**: Feature branching with pull requests
- **Commit Messages**: Conventional commit format

### Documentation
- **Format**: Markdown files
- **Location**: `docs/` directories in both client and server
- **Types**: API documentation, database design, deployment guides, development guides

### Testing
- **Backend**: Unit and integration tests with Python unittest
- **Frontend**: Component testing with Jest, E2E testing capabilities
- **API Testing**: Dedicated test suites for all endpoints
- **Continuous Integration**: Automated testing pipeline

### Database Management
- **Migrations**: Flask-Migrate for schema changes
- **Backup Strategy**: Regular database and file backups
- **Multiple Environments**: SQLite for development, MySQL for production

### Containerization
- **Docker**: Containerization for consistent deployment environments
- **Docker Compose**: Multi-container application management
- **Orchestration**: Kubernetes-ready configurations

### Deployment Options
1. **Docker Deployment** (Recommended):
   - Single command deployment with Docker Compose
   - Isolated environments for services
   - Easy scaling and management

2. **Manual Deployment**:
   - System package installation
   - Manual service configuration
   - Direct server management

### Monitoring & Logging
- **Application Logs**: Structured logging with rotation
- **Health Checks**: Built-in health endpoints
- **Performance Monitoring**: Database query optimization
- **Error Tracking**: Centralized error logging

### Security
- **Authentication**: JWT-based token authentication
- **Authorization**: Role-based access control
- **Data Protection**: Encryption at rest and in transit
- **Input Validation**: Comprehensive input sanitization
- **HTTPS**: SSL/TLS encryption support

## API Structure
- **Version**: v1 API endpoints
- **Authentication**: JWT token-based authentication
- **Endpoints**: 
  - `/api/v1/auth/*` - Authentication (login, refresh token)
  - `/api/v1/families/*` - Patient family management
  - `/api/v1/appointments/*` - Appointment scheduling and management
  - `/api/v1/health-records/*` - Health record creation and management
  - `/api/v1/hospitals/*` - Hospital integration and information
  - `/api/v1/hospital-appointments/*` - Hospital appointment booking and management

### Detailed API Endpoints

#### Authentication
- `POST /api/v1/auth/login` - User login with username/password
- `POST /api/v1/auth/refresh` - Refresh access token with refresh token

#### Patient & Family Management
- `GET /api/v1/families?page=1&limit=20&search=关键词` - Get families assigned to the recorder
- `GET /api/v1/families/{family_id}` - Get detailed family information

#### Appointment Management
- `GET /api/v1/appointments/today` - Get today's appointments
- `GET /api/v1/appointments?page=1&limit=20&status=scheduled&date_from=2024-01-01&date_to=2024-12-31` - Get appointment list
- `POST /api/v1/appointments` - Create new appointment
- `PUT /api/v1/appointments/{appointment_id}` - Update appointment
- `POST /api/v1/appointments/{appointment_id}/complete` - Complete appointment

#### Health Records
- `POST /api/v1/health-records` - Create health record (supports file uploads)

#### Hospital Integration
- `GET /api/v1/hospitals?search=北京&department=内科` - Get partner hospitals
- `GET /api/v1/hospitals/{hospital_id}/departments` - Get hospital departments
- `GET /api/v1/hospitals/{hospital_id}/departments/{department_id}/doctors` - Get department doctors
- `POST /api/v1/hospital-appointments` - Create hospital appointment
- `GET /api/v1/hospital-appointments/{appointment_id}` - Get hospital appointment details
- `PUT /api/v1/hospital-appointments/{appointment_id}` - Update hospital appointment results

### Error Response Format
All API endpoints follow a unified error response format:
```json
{
  "code": 400,
  "message": "错误描述信息"
}
```

### Common Error Codes
- 200: Request successful
- 400: Bad request parameters
- 401: Unauthorized or authentication failed
- 403: Insufficient permissions
- 404: Resource not found
- 500: Internal server error

### Authentication & Permissions
All authenticated endpoints require the following header:
```
Authorization: Bearer <access_token>
```

Role-based permissions:
- recorder: Access to patient management, appointment management, health records
- doctor: View patient health records, issue medical orders
- admin: Full system access

## Security Features
- JWT-based authentication for all API endpoints
- SHA256 password encryption
- Role-based access control
- HTTPS support for secure communication