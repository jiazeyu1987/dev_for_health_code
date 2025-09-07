# Client Architecture

## Overview
The client is a modern web frontend application built with Next.js 15.2.4 (React framework). It follows a component-based architecture with a focus on modular, reusable UI elements. The application uses TypeScript for type safety and Tailwind CSS for styling.

## Directory Structure
```
client/
├── app/                    # Main application pages and routing
│   ├── api/                # API integration layer
│   ├── login/              # Authentication pages
│   ├── patients/           # Patient management pages
│   ├── payments/           # Payment processing pages
│   ├── profile/            # User profile pages
│   ├── records/            # Health records pages
│   ├── schedule/           # Appointment scheduling pages
│   ├── service-record/     # Service record pages
│   ├── globals.css         # Global styles
│   ├── layout.tsx          # Root layout component
│   └── page.tsx            # Main landing page
├── components/             # Reusable UI components
├── hooks/                  # Custom React hooks
├── lib/                    # Library and utility functions
├── public/                 # Static assets
├── scripts/                # Utility scripts
├── styles/                 # CSS/SCSS style files
├── ui/                     # UI component library
├── .git/                   # Git repository
├── .gitignore              # Git ignore rules
├── package.json            # Node.js dependencies and scripts
├── next.config.mjs         # Next.js configuration
├── tsconfig.json           # TypeScript configuration
├── postcss.config.mjs      # PostCSS configuration
└── components.json         # Component configuration
```

## Technology Stack
- **Framework**: Next.js 15.2.4 (React 19)
- **Language**: TypeScript
- **Styling**: Tailwind CSS with PostCSS
- **UI Components**: Radix UI, shadcn/ui components
- **State Management**: React Context API
- **Form Handling**: React Hook Form with Zod validation
- **Date Handling**: date-fns
- **Icons**: Lucide React

## Core Components

### Pages (app/)
Main application pages organized by feature:
- `login/` - User authentication flows
- `patients/` - Patient management interface
- `payments/` - Payment processing UI
- `profile/` - User profile management
- `records/` - Health records viewing and editing
- `schedule/` - Appointment scheduling interface
- `service-record/` - Service record management

### UI Components (components/)
Reusable UI elements:
- `auth-provider.tsx` - Authentication context provider
- `bottom-navigation.tsx` - Mobile navigation component
- `dashboard.tsx` - Main dashboard interface
- `health-records.tsx` - Health records display
- `patient-list.tsx` - Patient listing component
- `patient-operations.tsx` - Patient management operations
- `patient-record-detail.tsx` - Detailed patient record view
- `patient-schedule-manager.tsx` - Patient appointment scheduling
- `payment-manager.tsx` - Payment processing interface
- `protected-route.tsx` - Route protection component
- `schedule-manager.tsx` - Schedule management interface
- `service-record-manager.tsx` - Service record management
- `theme-provider.tsx` - Theme context provider
- `wechat-*` - WeChat-specific UI components

### Supporting Directories
- `hooks/` - Custom React hooks for state and logic management
- `lib/` - Utility functions and helper libraries
- `public/` - Static assets like images and icons
- `scripts/` - Development and build scripts
- `styles/` - CSS/SCSS styling files
- `ui/` - Base UI components from shadcn/ui library

## Key Features
1. Responsive web design for desktop and mobile
2. Component-based architecture for reusability
3. Authentication and authorization flows
4. Patient management system with family profiles
5. Appointment scheduling interface with rescheduling capabilities
6. Health record management with multimedia support
7. Payment processing UI
8. WeChat integration components
9. Dark mode support with theme switching
10. Form validation with Zod schemas
11. Evidence collection UI (photos, audio, GPS location)
12. Hospital appointment booking interface
13. Medical collaboration features with doctor communication
14. Staff management interface with qualification tracking

### Typical User Workflow
1. Recorders start their day by checking the dashboard for scheduled visits
2. Navigation through patient families and individual patient records
3. Appointment management with rescheduling capabilities
4. Health data recording during home visits with evidence collection
5. Hospital appointment booking for patients
6. Communication with doctors through the medical collaboration platform

## Development Setup

### Environment Requirements
- **Node.js**: 18+ (recommended)
- **Package Manager**: npm or pnpm
- **Operating System**: Linux/Windows/macOS

### Project Structure
```
client/
├── app/                    # Main application pages and routing
│   ├── api/                # API integration layer
│   ├── login/              # Authentication pages
│   ├── patients/           # Patient management pages
│   ├── payments/           # Payment processing pages
│   ├── profile/            # User profile pages
│   ├── records/            # Health records pages
│   ├── schedule/           # Appointment scheduling pages
│   ├── service-record/     # Service record pages
│   ├── globals.css         # Global styles
│   ├── layout.tsx          # Root layout component
│   └── page.tsx            # Main landing page
├── components/             # Reusable UI components
├── hooks/                  # Custom React hooks
├── lib/                    # Library and utility functions
├── public/                 # Static assets
├── scripts/                # Utility scripts
├── styles/                 # CSS/SCSS style files
├── ui/                     # UI component library
├── .git/                   # Git repository
├── .gitignore              # Git ignore rules
├── package.json            # Node.js dependencies and scripts
├── next.config.mjs         # Next.js configuration
├── tsconfig.json           # TypeScript configuration
├── postcss.config.mjs      # PostCSS configuration
└── components.json         # Component configuration
```

### Development Scripts
- `dev` - Run development server (`next dev`)
- `build` - Create production build (`next build`)
- `start` - Start production server (`next start`)
- `lint` - Run linter (`next lint`)

### Development Workflow
1. Install dependencies: `npm install` or `pnpm install`
2. Start development server: `npm run dev` or `pnpm dev`
3. Access application at `http://localhost:3000`
4. Make changes to components/pages
5. See live updates in browser

### Code Standards
- TypeScript for type safety
- Tailwind CSS for styling
- React Hooks for state management
- Component-based architecture
- Responsive design principles
- Accessibility best practices

### Adding New Features
1. **Create New Pages**: Add new directories in `app/` with page.tsx files
2. **Create New Components**: Add component files in `components/` directory
3. **Add New API Integrations**: Extend functionality in `app/api/` directory
4. **Create Custom Hooks**: Add reusable logic in `hooks/` directory

### Testing
- Component testing with Jest
- End-to-end testing with Cypress
- Visual regression testing
- Accessibility testing

### Deployment
1. **Build Application**: `npm run build` or `pnpm build`
2. **Start Production Server**: `npm run start` or `pnpm start`
3. **Docker Deployment**: Use provided Dockerfile
4. **Cloud Deployment**: Vercel, Netlify, or other platforms

### Environment Variables
Key environment variables:
- `NEXT_PUBLIC_API_URL`: Backend API endpoint
- `NEXT_PUBLIC_APP_NAME`: Application name
- `NEXT_PUBLIC_VERSION`: Application version

## Dependencies
The client uses a comprehensive set of modern React libraries including:
- Radix UI components for accessible UI primitives
- React Hook Form for form handling
- Zod for validation
- Date-fns for date manipulation
- Lucide React for icons
- Tailwind CSS for styling