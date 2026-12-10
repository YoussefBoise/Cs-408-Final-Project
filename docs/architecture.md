# Aladdin's BMS — System Architecture

## Overview

Aladdin's BMS is a Django-based, multi-business management application for food trailers and similar small businesses.

The application uses server-rendered Django templates and Bootstrap for its user interface.

## Deployment Architecture

```mermaid
flowchart TD
    User[Web Browser] --> Nginx[Nginx Web Server]
    Nginx --> Gunicorn[Gunicorn]
    Gunicorn --> Django[Django Application]

    Django --> Accounts[Accounts App]
    Django --> Dashboard[Dashboard App]
    Django --> Support[Support App]

    Accounts --> Database[(PostgreSQL)]
    Dashboard --> Database
    Support --> Database

    Django --> Templates[Django Templates and Bootstrap]
```

## Application Components

### Accounts

The Accounts app handles:

- User registration and authentication
- Login and logout
- Business profile creation
- Business settings
- Team memberships
- Owner, Manager, and Employee roles
- Business-based access control

### Dashboard

The Dashboard app handles:

- Menu management
- Inventory management
- Event planning
- Sales tracking
- Payment method tracking
- Expense management
- Financial calculations and reporting
- Search functionality

### Support

The Support app handles:

- Consultation requests
- Pricing quote requests
- Request validation
- Support request storage
- Administrative review of requests

The website also provides a basic FAQ help chat using predefined responses.

## Business Data Relationships

```mermaid
erDiagram
    USER ||--o{ BUSINESS_MEMBERSHIP : has
    BUSINESS_PROFILE ||--o{ BUSINESS_MEMBERSHIP : has

    BUSINESS_PROFILE ||--o{ MENU_ITEM : owns
    BUSINESS_PROFILE ||--o{ INVENTORY_ITEM : owns
    BUSINESS_PROFILE ||--o{ EVENT : owns
    BUSINESS_PROFILE ||--o{ SALE : owns
    BUSINESS_PROFILE ||--o{ EXPENSE : owns

    MENU_ITEM ||--o{ SALE : recorded_in
    EVENT o|--o{ SALE : associated_with
    EVENT o|--o{ EXPENSE : associated_with
```

## Data Isolation

Aladdin's BMS supports multiple businesses using business-specific database records.

Each business has a BusinessProfile.

Users are connected to businesses through BusinessMembership records.

Each membership has an assigned role:

- Owner
- Manager
- Employee

Dashboard views filter business records based on the user's active business.

This prevents users from accessing another business's menu items, inventory, events, sales, or expenses through the application's authorized views.

Sales and expense forms also restrict related records to the active business.

## Databases

The application uses Django's Object-Relational Mapper (ORM).

Supported databases include:

- SQLite for standalone local development
- PostgreSQL for production deployment

Database schema changes are managed using Django migrations.

Migrations are stored in version control to preserve the application's database history.

Automated Django tests use separate temporary test databases.

## Authentication and Security

Django's built-in authentication system manages user accounts.

Authentication features include:

- Secure password hashing
- Login and logout
- Session-based authentication
- Login-required views
- Role-based permissions
- Business-specific data filtering
- CSRF protection for forms
- Form validation

Sensitive configuration values, including database credentials and Django secret keys, are loaded from environment variables.

The `.env` file is excluded from version control.

## Testing and Quality Assurance

The application uses Django's built-in automated testing framework.

Tests cover:

- Database models
- Authentication
- Business registration
- Role-based permissions
- Business data isolation
- Menu management
- Inventory management
- Event management
- Sales management
- Payment methods
- Expense tracking
- Financial calculations
- Search functionality
- Consultation and quote requests
- Form validation

Checkpoint 10 completed with 123 passing automated tests.

Checkpoint 13 expands testing with:

- Integration tests
- Test coverage reporting
- Automated static analysis
- GitHub Actions continuous integration

## Continuous Integration

Checkpoint 13 introduces a GitHub Actions workflow.

The workflow is designed to run:

1. Django system checks
2. Database migration verification
3. Ruff static analysis
4. Automated tests
5. Test coverage measurement
6. PostgreSQL integration tests

These checks help identify problems before code is merged into the main branch.

## Cloud Deployment

The application is deployed using Amazon Web Services EC2.

The production architecture includes:

- AWS EC2 running Ubuntu Linux
- Nginx as the web server and reverse proxy
- Gunicorn as the Python application server
- Django as the application framework
- PostgreSQL as the relational database
- systemd for managing the application service

Deployment scripts are stored in the repository.

The deployment process includes:

1. Running automated tests
2. Transferring application files to EC2
3. Installing dependencies
4. Applying database migrations
5. Collecting static files
6. Restarting Gunicorn
7. Checking the website response

## Project Development Workflow

Development is organized using Git and GitHub.

The workflow includes:

1. Creating GitHub Issues for planned features
2. Creating feature branches
3. Implementing application changes
4. Running automated tests
5. Committing changes with issue references
6. Opening pull requests
7. Reviewing changes
8. Merging completed work into the main branch

This approach provides traceability between requirements, development work, and completed features.

## Current Limitations

- Square transactions are recorded manually.
- The FAQ helper is not a live chat service.
- Support requests are stored in the database rather than automatically emailed.
- Inventory does not automatically decrease when a sale occurs.
- Financial reports depend on the sales and expenses recorded by users.
- Existing sales with unknown payment methods are labeled "Unspecified (legacy)."

## Future Improvements

Planned improvements include:

- Employee management and payroll tracking
- Financial charts and detailed expense reporting
- Docker and Docker Compose support
- Database backup and restoration procedures
- Automated security scanning
- Application monitoring and error tracking
- Accessibility improvements
- Additional production security enhancements

## Conclusion

Aladdin's BMS demonstrates full-stack application development and software engineering practices through a multi-business management platform.

The project combines database design, authentication, authorization, automated testing, version control, issue tracking, cloud deployment, and software documentation.

The goal is to create practical business management software while following professional software engineering development practices.


## Checkpoint 14 — Containerized Architecture

The application now supports Docker-based development
with separate application, database, and cache services.

### Docker Architecture

```mermaid
flowchart TD
    A[Web Browser] --> B[Django Application]
    B --> C[PostgreSQL 16]
    B --> D[Redis 7 Cache]
    C --> E[Persistent Docker Volume]
    C --> F[Database Backup Script]
    F --> G[Local Backup Storage]
```

### Production Architecture

```mermaid
flowchart TD
    A[Web Browser] -->|HTTPS 443| B[Nginx]
    B --> C[Gunicorn]
    C --> D[Django Application]
    D --> E[PostgreSQL]
    F[Let's Encrypt] --> B
    G[Certbot Renewal] --> F
    E --> H[Production Backups]
```

### Development Environment

The project supports three development options:

- Standalone Python virtual environment
- Docker Compose with PostgreSQL and Redis
- VS Code DevContainer with SQLite

Each environment uses separate database configuration.

### Continuous Integration and Security

```mermaid
flowchart TD
    A[Feature Branch] --> B[Pull Request]
    B --> C[Automated Tests]
    B --> D[Ruff Static Analysis]
    B --> E[Coverage Reporting]
    B --> F[PostgreSQL Integration Tests]
    B --> G[CodeQL Security Analysis]
    C --> H[Code Review]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[Main Branch]
    I --> J[Manual EC2 Deployment]
```

Dependabot monitors Python packages, Docker images,
and GitHub Actions dependencies.

CodeQL is configured to analyze Python source code.
Successful execution must be verified through GitHub Actions.

### Database Reliability

PostgreSQL database reliability is supported through:

- Persistent Docker volumes
- Timestamped database backups
- Database restoration testing
- Production backups before deployment
- Restricted backup file permissions

### Security Architecture

Production security includes:

- Let's Encrypt TLS certificates
- Automatic certificate renewal
- HTTPS redirection
- Secure session and CSRF cookies
- Django authentication and authorization
- Business-specific data isolation
- Environment-based credentials
- GitHub secret push protection
- Non-root Docker application execution

### Current Infrastructure Limitations

- Production uses an IP address instead of a domain name.
- HSTS subdomain and preload protection are not applicable
  to the current IP-based deployment.
- Redis is verified in Docker but not configured in production.
- Production deployment is manually initiated.
- External SMTP delivery is not configured.
- Production database backups are stored on the EC2 instance.
- Off-site backups and scheduled database backups are future improvements.



## Checkpoint 15 — Monitoring and Accessibility Architecture

### Application Monitoring

```mermaid
flowchart TD
    A[Incoming Request] --> B[Monitoring Middleware]
    B --> C[Django Application]
    C --> D[Database]
    C --> E[Cache]
    B --> F[Structured JSON Logs]
    F --> G[Systemd Journal]
    H[GitHub Actions Scheduler] --> I[Health Endpoint]
    I --> D
    I --> E
    I --> J{Healthy?}
    J -->|Yes| K[Successful Check]
    J -->|No| L[GitHub Issue Alert]
```

### Internationalization

Django LocaleMiddleware determines the selected language.

The shared navigation provides a language selector.
Translation catalogs provide English and Spanish interface text.

Spanish localization currently covers common interface elements
rather than all application content.

### Accessibility Architecture

```mermaid
flowchart TD
    A[GitHub Pull Request] --> B[Start Django]
    B --> C[Playwright Browser]
    C --> D[Desktop Viewport]
    C --> E[Mobile Viewport]
    D --> F[Axe Accessibility Analysis]
    E --> F
    F --> G[JSON Accessibility Report]
    G --> H[GitHub Actions Artifact]
```

Accessibility improvements are shared through the base template
and applied throughout the application.

### Monitoring Limitations

- Error records are stored in application logs.
- Automated alerts monitor production availability.
- Scheduled checks may occasionally be delayed.
- Centralized external error tracking is not configured.
- Automated accessibility audits cover selected public pages.
- Spanish localization is partial.
