# CLAUDE.md
This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a full-stack healthcare platform consisting of:
- **Frontend**: Next.js 15 React application with TypeScript and Tailwind CSS
- **Backend**: Flask-based API server for healthcare management

The system provides a professional work platform for caregivers in home medical services, including patient family management, appointment scheduling, service packages, personnel management, risk control, and medical collaboration features.

## Architecture

```
ProjectRC/
├── client/              # Next.js frontend application
│   ├── app/            # Next.js app router pages
│   ├── components/     # Reusable React components
│   ├── lib/           # Utility libraries and configurations
│   └── package.json   # Frontend dependencies
├── server/             # Flask backend application
│   ├── app/           # Flask application code
│   │   ├── models/    # Database models (SQLAlchemy)
│   │   ├── views/     # API endpoints
│   │   ├── services/  # Business logic layer
│   │   └── utils/     # Helper utilities
│   ├── testing/       # API test suite
│   └── run.py         # Application entry point
├── restart_client.bat  # Windows batch script to restart client
└── restart_server.bat  # Windows batch script to restart server
```

## Common Development Commands

### Frontend (Next.js)
```bash
cd client

# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

### Backend (Flask)
```bash
cd server

# Install Python dependencies
pip install -r requirements.txt

# Initialize database
python run.py init_db
# or
flask init_db

# Create admin user
python run.py create_admin
# or
flask create_admin

# Run development server
python run.py

# Run API tests
python run_api_tests.py
# or
python testing/run_tests.py

# Database utilities
python init_db.py                 # Initialize database with sample data
python create_recorders.py        # Create test recorder accounts
python migrate_database.py        # Database migration utility
python init_service_packages.py   # Initialize service packages
python fix_constraints.py         # Fix database constraints

# Database testing and debugging
python simple_test.py           # Basic unit tests
python test_db.py              # Database integration tests
python check_db_data.py        # Check database data
python check_db_instance.py    # Verify database instance
python check_users.py          # Check user data
python debug_db.py             # Database debugging

# Flask shell for debugging (with pre-loaded models)
flask shell
```

### Quick Start (Windows)
```bash
# Start backend server
restart_server.bat

# Start frontend dev server  
restart_client.bat
```

## Technology Stack

### Frontend
- **Framework**: Next.js 15.2.4 with App Router
- **Language**: TypeScript 5
- **Styling**: Tailwind CSS v4.1.9 with shadcn/ui components
- **State Management**: React 19 hooks and context
- **Form Handling**: React Hook Form with Zod 3.25.67 validation
- **UI Components**: Radix UI primitives (latest versions), Lucide icons
- **Charts**: Recharts for data visualization
- **Other**: Next themes, Sonner for notifications, class-variance-authority for styling

### Backend
- **Framework**: Flask 2.3.3 with SQLAlchemy 2.0.21 ORM
- **Database**: MySQL 8.0+ (PyMySQL 1.1.0 connector)
- **Authentication**: Flask-JWT-Extended 4.5.2
- **Caching**: Redis 5.0.1, Flask-Caching 2.1.0
- **Message Queue**: Celery 5.3.4 + Redis
- **Testing**: Custom API test suite in `testing/` directory
- **Deployment**: Gunicorn 21.2.0 for production

## Key Implementation Details

### Frontend Architecture
- Uses Next.js App Router with TypeScript
- Component library based on shadcn/ui and Radix UI
- Path aliases configured: `@/*` maps to project root
- Tailwind CSS v4 with PostCSS configuration
- Image optimization disabled for development
- ESLint and TypeScript errors ignored during builds for development

### Backend Architecture
- Application factory pattern in `app/__init__.py`
- Modular structure with clear separation of concerns:
  - **Models**: Database schema using SQLAlchemy (user.py, patient.py, appointment.py, health_record.py, hospital.py)
  - **Views**: RESTful API endpoints with JWT authentication (auth, patient, appointment, hospital, health, service_package blueprints)
  - **Services**: Business logic separated from API layer
  - **Utils**: Reusable helper functions and decorators
- Flask extensions: SQLAlchemy, Migrate, JWT-Extended, CORS, Caching, Celery
- CLI commands available via Flask CLI for database operations and user management
- Comprehensive JWT error handling with detailed logging for token validation issues

### Authentication & Security
- JWT tokens for API authentication (access: 2h, refresh: 30d)
- Role-based access control (recorder, admin, doctor)
- Password hashing using Werkzeug utilities
- All API endpoints require authentication except login/registration

### Database Design
Core entities include users, recorders, doctors, families, patients, service packages, appointments, health records, medical orders, and hospital partnerships with proper foreign key relationships.

### API Structure
RESTful APIs organized by resource:
- `/api/v1/auth/` - Authentication endpoints
- `/api/v1/families/` - Patient family management  
- `/api/v1/appointments/` - Appointment scheduling
- `/api/v1/health-records/` - Health record management
- `/api/v1/hospitals/` - Hospital partnership management
- `/api/v1/service-packages/` - Service package management

## Testing

### Backend API Testing
Comprehensive test suite in `server/testing/`:

```bash
# Run all API tests
cd server
python run_api_tests.py

# Run specific test modules
python testing/test_auth.py
python testing/test_patient.py  
python testing/test_appointment.py
python testing/test_hospital.py

# Run single test using the test runner
python run_api_tests.py testing/test_auth.py
```

Test modules cover:
- Authentication (login, token refresh, registration)
- Patient and family management
- Appointment scheduling and management
- Hospital partnerships and appointments

### Database Testing
```bash
cd server
python simple_test.py    # Basic unit tests
python test_db.py        # Database integration tests

# Additional database utilities
python check_db_data.py       # Check database data
python check_db_instance.py   # Verify database instance
python check_users.py         # Check user data
python debug_db.py            # Database debugging
python create_recorders.py    # Create test recorder accounts
python migrate_database.py    # Database migration utility
```

## Development Workflow

### Adding Frontend Features
1. Create components in `client/components/`
2. Add pages in `client/app/` using App Router
3. Use TypeScript for type safety
4. Follow existing component patterns and naming conventions

### Adding Backend APIs
1. Create view files in `server/app/views/`
2. Implement business logic in `server/app/services/`
3. Define/modify models in `server/app/models/`
4. Register new blueprints in `server/app/__init__.py`
5. Add tests in `server/testing/`

### Database Changes
Use Flask-Migrate for schema changes:
```bash
cd server
flask db migrate -m "Description of changes"
flask db upgrade
```

## Configuration

### Frontend Environment
- Environment variables in `client/.env.local`
- Next.js configuration in `client/next.config.mjs`
- TypeScript configuration in `client/tsconfig.json`
- PostCSS configuration in `client/postcss.config.mjs`
- Tailwind CSS v4 configured with PostCSS plugin

### Backend Environment  
Key environment variables for Flask app:
- `SECRET_KEY`: Flask secret key
- `DATABASE_URL`: MySQL connection string
- `JWT_SECRET_KEY`: JWT signing key
- `REDIS_URL`: Redis connection
- `UPLOAD_FOLDER`: File upload directory
- `FLASK_ENV`: Environment mode (development, production)

### Documentation Structure
The server includes comprehensive documentation in `server/docs/`:
- API documentation
- Database schema documentation  
- Deployment guides
- Development guidelines
- Requirements specifications
- Security protocols
- Testing documentation
- Troubleshooting guides

## Deployment

### Local Development
Use the provided batch scripts on Windows:
- `restart_server.bat`: Restarts Flask development server
- `restart_client.bat`: Restarts Next.js development server

### Production
- Frontend: `npm run build && npm start` 
- Backend: `gunicorn --bind 0.0.0.0:5000 --workers 4 run:app`
- Docker: `docker-compose up -d` (multi-container setup)

## Important Development Guidelines

> Think carefully and implement the most concise solution that changes as little code as possible.

### USE SUB-AGENTS FOR CONTEXT OPTIMIZATION

#### 1. Always use the file-analyzer sub-agent when asked to read files.
The file-analyzer agent is an expert in extracting and summarizing critical information from files, particularly log files and verbose outputs. It provides concise, actionable summaries that preserve essential information while dramatically reducing context usage.

#### 2. Always use the code-analyzer sub-agent when asked to search code, analyze code, research bugs, or trace logic flow.
The code-analyzer agent is an expert in code analysis, logic tracing, and vulnerability detection. It provides concise, actionable summaries that preserve essential information while dramatically reducing context usage.

#### 3. Always use the test-runner sub-agent to run tests and analyze the test results.
Using the test-runner agent ensures full test output is captured for debugging, main conversation stays clean and focused, context usage is optimized, all issues are properly surfaced, and no approval dialogs interrupt the workflow.

### Development Philosophy

#### Error Handling
- **Fail fast** for critical configuration (missing text model)
- **Log and continue** for optional features (extraction model)  
- **Graceful degradation** when external services unavailable
- **User-friendly messages** through resilience layer

#### Testing Philosophy
- Always use the test-runner agent to execute tests
- Do not use mock services for anything ever
- Do not move on to the next test until the current test is complete
- If the test fails, consider checking if the test is structured correctly before deciding we need to refactor the codebase
- Tests to be verbose so we can use them for debugging

### ABSOLUTE RULES

- NO PARTIAL IMPLEMENTATION
- NO SIMPLIFICATION: no "//This is simplified stuff for now, complete implementation would blablabla"
- NO CODE DUPLICATION: check existing codebase to reuse functions and constants. Read files before writing new functions. Use common sense function name to find them easily.
- NO DEAD CODE: either use or delete from codebase completely
- IMPLEMENT TEST FOR EVERY FUNCTIONS
- NO CHEATER TESTS: test must be accurate, reflect real usage and be designed to reveal flaws. No useless tests! Design tests to be verbose so we can use them for debugging.
- NO INCONSISTENT NAMING: read existing codebase naming patterns
- NO OVER-ENGINEERING: Don't add unnecessary abstractions, factory patterns, or middleware when simple functions would work. Don't think "enterprise" when you need "working"
- NO MIXED CONCERNS: Don't put validation logic inside API handlers, database queries inside UI components, etc. instead of proper separation
- NO RESOURCE LEAKS: Don't forget to close database connections, clear timeouts, remove event listeners, or clean up file handles

### Core Guidelines

- Do what has been asked; nothing more, nothing less
- ALWAYS prefer editing existing files over creating new ones
- NEVER proactively create documentation files unless explicitly requested

## Default Test Accounts

The system creates these test accounts during initialization:
- **Admin**: admin / admin123  
- **Recorder**: recorder001 / recorder123
- **Doctor**: doctor001 / doctor123

