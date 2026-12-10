# Aladdin's BMS — Business Management System

![CI](https://github.com/YoussefBoise/Cs-408-Final-Project/actions/workflows/ci.yml/badge.svg)

## Project Overview

Aladdin's BMS is a full-stack business management application developed using Python, Django, PostgreSQL, HTML, CSS, and Bootstrap.

The project originally began as a Food Trailer Management System for CS 408 at Boise State University. It has since been expanded for the CS 471 Individual Portfolio Project to demonstrate professional software engineering practices.

The goal is to provide food truck, food trailer, and small business owners with one centralized platform to manage their operations.

The application supports multiple businesses with separate accounts, role-based access control, and business-specific data.

## Technology Stack

- Python 3.12+
- Django 6.1.2
- PostgreSQL
- SQLite (local development)
- HTML5
- CSS3
- Bootstrap 5.3.3
- JavaScript
- Django Templates
- Gunicorn
- Nginx
- AWS EC2
- Git and GitHub
- Django's built-in testing framework

Checkpoint 13 also introduces:

- GitHub Actions
- Coverage.py
- Ruff
- PostgreSQL integration testing

## Application Features

### Business Dashboard

The dashboard provides an overview of business activity.

Features include:

- Total revenue
- Total expenses
- Estimated profit
- Upcoming events
- Upcoming application deadlines
- Low-stock inventory
- Recent sales
- Recent expenses

Dashboard information is retrieved from the database.

### Business Accounts and Authentication

The application supports:

- User registration
- Login and logout
- Business registration
- Business profile management
- Business settings
- Multiple businesses
- Business-specific data
- Role-based permissions

Three user roles are supported:

- Owner
- Manager
- Employee

Each role has different permissions.

### Menu Management

Users with appropriate permissions can:

- Add menu items
- View menu items
- Edit menu items
- Set menu prices
- Manage availability
- Delete menu items

Items associated with recorded sales cannot be deleted.

### Inventory Management

Inventory functionality includes:

- Adding ingredients and supplies
- Tracking quantities
- Recording measurement units
- Tracking inventory costs
- Setting low-stock thresholds
- Identifying low-stock inventory
- Editing and deleting inventory records

An item is considered low stock when its quantity is less than or equal to its configured threshold.

### Event Management

Users can:

- Create events
- Record event locations
- Track event dates
- Record application deadlines
- Record application fees
- Update application statuses
- Add notes
- Edit and delete events

Supported event statuses include:

- Not Applied
- Applied
- Accepted
- Rejected
- Attending

### Sales Management

Sales tracking includes:

- Recording sales
- Selecting menu items
- Recording quantities
- Recording unit prices
- Associating sales with events
- Editing and deleting sales

Supported payment methods:

- Cash
- Venmo
- Square
- Other

Square transactions are recorded manually.

Existing sales without a known payment method are labeled "Unspecified (legacy)."

Revenue is calculated using the recorded sale quantity and unit price.

### Expense Management

Users can:

- Record business expenses
- Select expense categories
- Record stores or vendors
- Record quantities
- Track expense amounts
- Associate expenses with events
- Edit and delete expenses

Expense categories include:

- Ingredients
- Event Fees
- Supplies
- Fuel
- Equipment
- Repairs
- Permits
- Other

### Financial Reporting

The Financial Summary page calculates:

Total Revenue = Sum of (Sale Quantity × Unit Price)

Estimated Profit = Total Revenue - Total Expenses

Reports can be viewed for:

- The entire business
- Individual events

Financial calculations use business-specific records.

### Conditional Search

The application allows users to search records using filters.

Search functionality includes:

- Events by name, location, date, deadline, and status
- Menu items by name, description, and category
- Inventory by name and category
- Expenses by description, category, vendor, and date

Invalid search values are handled with validation messages.

Search results are limited to 100 records.

### Customer Support

Checkpoint 10 introduced customer support functionality.

Features include:

- Consultation request forms
- Pricing quote request forms
- Public support pages
- Support contact information
- Database storage for submitted requests
- Django Admin interface for reviewing requests

Requests can be submitted without creating an account.

### Website Help Chat

The website includes a basic automated FAQ helper.

It provides predefined answers about:

- Payment methods
- Business registration
- User accounts
- Permissions
- Consultations and quotes

The helper is not an AI-powered chatbot or live support service.

## Project Structure

```text
Cs-408-Final-Project/
|
|-- accounts/
|   |-- migrations/
|   |-- templates/accounts/
|   |-- access.py
|   |-- forms.py
|   |-- models.py
|   |-- views.py
|   |-- tests.py
|
|-- config/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|
|-- dashboard/
|   |-- migrations/
|   |-- templates/dashboard/
|   |-- models.py
|   |-- forms.py
|   |-- views.py
|   |-- finance.py
|   |-- tests.py
|   |-- test_cp6.py
|   |-- test_cp7.py
|   |-- test_cp10.py
|   |-- test_integration.py
|
|-- support/
|   |-- migrations/
|   |-- templates/support/
|   |-- models.py
|   |-- forms.py
|   |-- views.py
|   |-- tests.py
|
|-- deploy/
|   |-- setup-ec2.sh
|   |-- deploy.sh
|   |-- foodtrailer.service
|
|-- docs/
|   |-- architecture.md
|
|-- .github/
|   |-- workflows/
|   |   |-- ci.yml
|   |-- PULL_REQUEST_TEMPLATE.md
|
|-- .coveragerc
|-- .env.example
|-- .gitignore
|-- manage.py
|-- pyproject.toml
|-- requirements.txt
|-- requirements-dev.txt
|-- start.sh
|-- README.md
```

Some engineering files shown above are being added during Checkpoint 13.

## Local Installation

### Requirements

- Git
- Python 3.12 or newer
- Python virtual environment support
- Internet access for installing dependencies

PostgreSQL is optional for standalone development.

### 1. Clone the Repository

```bash
git clone https://github.com/YoussefBoise/Cs-408-Final-Project.git

cd Cs-408-Final-Project
```

### 2. Start the Application

On Linux:

```bash
chmod +x start.sh
./start.sh
```

On Windows Git Bash:

```bash
bash start.sh
```

The startup script:

1. Creates a Python virtual environment.
2. Installs application dependencies.
3. Checks the Django configuration.
4. Applies database migrations.
5. Starts the development server.

Open:

http://127.0.0.1:8000/

Press Ctrl+C to stop the server.

## Database Configuration

The application supports SQLite and PostgreSQL.

SQLite can be used for standalone local development.

PostgreSQL is supported for development and production deployment.

### Environment Variables

Copy `.env.example` to `.env`.

Example configuration:

```dotenv
DB_NAME=foodtrailer
DB_USER=foodtrailer_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432

DJANGO_SECRET_KEY=your_generated_secret_key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

APP_SUPPORT_EMAIL=your_support_email@example.com
```

Replace example values with the correct configuration.

The `.env` file must not be committed to GitHub.

If PostgreSQL is configured, Django uses the configured PostgreSQL database.

### Apply Database Migrations

```bash
python manage.py migrate
```

### Verify Migrations

```bash
python manage.py makemigrations --check
```

Database migrations are maintained under version control.

## Authentication and Permissions

Aladdin's BMS uses Django's authentication system.

Business access is managed through business memberships.

### Role Permissions

| Feature | Owner | Manager | Employee |
|---|---|---|---|
| View menu and inventory | Yes | Yes | Yes |
| Manage menu and inventory | Yes | Yes | No |
| View events | Yes | Yes | Yes |
| Manage events | Yes | Yes | No |
| Manage sales and expenses | Yes | Yes | No |
| View financial reports | Yes | Yes | No |
| Edit business settings | Yes | No | No |
| Manage team members | Yes | No | No |

Business records are filtered according to the user's active business.

This helps prevent unauthorized access to another business's records.

## Software Engineering Practices

The project incorporates software engineering practices as part of the CS 471 Individual Portfolio Project.

### Version Control

Git and GitHub are used to manage source code.

Development uses feature branches and pull requests.

Completed changes are merged into the main branch.

### Issue Tracking

GitHub Issues are used to:

- Track development checkpoints
- Organize tasks
- Document requirements
- Record completed features
- Connect development work to project goals

### Pull Requests and Code Review

The project uses a pull request workflow.

Pull requests are associated with GitHub Issues.

A pull request template provides a checklist for:

- Code changes
- Testing
- Permissions
- Security
- Database migrations
- Documentation
- Self-review

### Database Design

The project uses a relational database.

Django models define the application's database structure.

Relationships include:

- Users and business memberships
- Businesses and menu items
- Businesses and inventory
- Businesses and events
- Businesses and sales
- Businesses and expenses
- Sales and menu items
- Events and financial records

Schema migrations are maintained under version control.

## Automated Testing

The application uses Django's built-in testing framework.

Automated tests cover:

- Database models
- Authentication
- Registration
- Business permissions
- Business data isolation
- Menu management
- Inventory management
- Event management
- Sales management
- Payment methods
- Expense tracking
- Financial calculations
- Conditional search
- Consultation requests
- Form validation

### Run All Tests

```bash
python manage.py test
```

### Previous Test Results

- Checkpoint 7: 85 tests passed
- Checkpoint 9: 102 tests passed
- Checkpoint 10: 123 tests passed

Checkpoint 13 adds additional integration tests.

## Code Coverage

Checkpoint 13 introduces coverage reporting using Coverage.py.

### Install Development Dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### Generate Coverage Reports

```bash
coverage run manage.py test
coverage report --show-missing
coverage html
```

The HTML report is generated in:

```text
htmlcov/index.html
```

Coverage measures application code across:

- accounts
- dashboard
- support

Test and migration files are excluded from the coverage calculation.

### Coverage Result

### Coverage Result

The application achieved **86% automated test coverage**
using Coverage.py.

Verification results:
- 126 automated tests passed
- Django system checks passed
- Ruff static analysis passed
- No missing database migrations
- HTML coverage report generated successfully

Coverage was measured on December 8, 2026.

## Static Analysis

Checkpoint 13 introduces Ruff for Python static analysis.

Run:

```bash
ruff check .
```

Ruff is configured through `pyproject.toml`.

The configuration checks for selected critical Python errors.

## Continuous Integration

Checkpoint 13 adds GitHub Actions continuous integration.

The workflow is designed to run when code is pushed or a pull request is opened.

Checks include:

1. Django system checks
2. Database migration verification
3. Ruff static analysis
4. Automated testing
5. Coverage reporting
6. PostgreSQL integration tests

The CI workflow must pass before Checkpoint 13 is considered complete.

### CI Workflow

The configuration is located at:

```text
.github/workflows/ci.yml
```

### CI Status

Checkpoint 13 implementation and verification are in progress.

## Integration Testing

Checkpoint 13 introduces integration tests that verify complete application workflows.

Integration tests cover:

- Business registration
- User authentication
- Menu item creation
- Sale recording
- Financial reporting
- Consultation request submission
- Business data isolation

The integration tests are designed to run with Django's test framework.

GitHub Actions also includes a PostgreSQL integration testing job.

## System Architecture

The application architecture is documented in:

[System Architecture](docs/architecture.md)

The architecture documentation includes:

- System overview
- Deployment architecture
- Application components
- Database relationships
- Authentication and permissions
- Data isolation
- Testing and quality assurance
- Cloud deployment
- Development workflow

Mermaid diagrams are used to visualize the system.

## AWS EC2 Deployment

The project includes deployment scripts for an AWS EC2 Ubuntu server.

The deployment stack includes:

- AWS EC2
- Ubuntu Linux
- Nginx
- Gunicorn
- PostgreSQL
- Django
- systemd

Previously documented application address:

http://34.221.130.61/

The current live deployment and production configuration should be verified before the final portfolio submission.

### Deployment Scripts

#### `start.sh`

Creates the local development environment and starts Django.

#### `deploy/setup-ec2.sh`

Configures the EC2 server.

It installs and configures necessary services and dependencies.

#### `deploy/deploy.sh`

Deploys application updates to EC2.

The deployment script:

1. Runs automated tests.
2. Transfers application files.
3. Installs dependencies.
4. Applies migrations.
5. Collects static files.
6. Restarts Gunicorn.
7. Checks the website response.

### Deploy to EC2

```bash
bash deploy/deploy.sh -h 34.221.130.61 -i RSA.pem
```

A valid private SSH key is required.

### Production Configuration

Production environment variables should include:

```dotenv
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=34.221.130.61
```

Production requires its own secure secret key and database credentials.

## Development Checkpoints

### Completed

- Checkpoints 1–7: Original Food Trailer Management System
- Checkpoint 9: Business authentication and data isolation
- Checkpoint 10: Payment methods and customer support

### Project Organization

- Checkpoint 8: GitHub issues, branches, and workflow organization established; remaining branch-protection and review requirements are being finalized

### In Progress

- Checkpoint 13: Automated testing, CI, coverage, static analysis, integration testing, and architecture documentation

### Planned Improvements

- Checkpoint 11: Employee management and payroll
- Checkpoint 12: Financial charts and expense reporting
- Checkpoint 14: Docker, database backups, and security improvements
- Checkpoint 15: Monitoring, accessibility, and extra credit
- Checkpoint 16: Final testing, documentation, and portfolio presentation

## Security Practices

The application currently uses:

- Django authentication
- Password hashing
- Role-based permissions
- Business data isolation
- CSRF protection
- Server-side form validation
- Environment-based configuration
- Git exclusions for private keys and `.env` files

Additional security work is planned for Checkpoint 14.

This includes:

- Dependency vulnerability scanning
- Code scanning
- Secret scanning
- HTTPS configuration
- Database backup and restoration procedures

## Current Limitations

- Square transactions are entered manually.
- The help chat is a predefined FAQ assistant, not a live support service.
- Consultation requests are stored in the database without automated email notifications.
- Inventory does not automatically decrease when a sale is recorded.
- Estimated profit includes only recorded revenue and expenses.
- Search results are limited to 100 records.
- Existing sales with unknown payment methods are labeled "Unspecified (legacy)."
- Additional production hardening and security verification are planned.

## Future Improvements

Potential future features include:

- Employee management
- Payroll tracking
- Expense charts
- Monthly and yearly financial reporting
- Docker support
- Automated database backups
- Application monitoring
- Error tracking
- Accessibility improvements
- Automated deployment
- Additional security improvements

## Author

Youssef Ebed

Boise State University

CS 408 — Full Stack Web Development

CS 471 — Software Engineering

Fall 2026

## Project Repository

[GitHub Repository](https://github.com/YoussefBoise/Cs-408-Final-Project)

## Conclusion

Aladdin's BMS is a full-stack business management application designed for food trailer and small business owners.

The project demonstrates practical software engineering concepts through authentication, database management, role-based permissions, testing, issue tracking, version control, and cloud deployment.

The CS 471 Individual Portfolio Project expands the application by incorporating additional professional development practices such as automated testing, continuous integration, code coverage, static analysis, architecture documentation, and structured development workflows.


## Checkpoint 14 — Docker, Database Management and Security

### Docker Environment

The application supports a containerized development environment
using Docker and Docker Compose.

Services include:

- Django with Python 3.14
- PostgreSQL 16
- Redis 7

PostgreSQL uses a persistent Docker volume.
Redis provides a separate cache database.

### Docker Startup

Copy the example environment configuration:

    cp .env.docker.example .env.docker

Replace the placeholder credentials with secure random values.

Start the application:

    docker compose --env-file .env.docker up --build -d

View running containers:

    docker compose --env-file .env.docker ps

Local application:

http://localhost:8000/

Stop the containers:

    docker compose --env-file .env.docker down

### Development Container

A VS Code DevContainer is provided under .devcontainer/.

The development environment includes Python, project dependencies,
Django, Ruff, Coverage.py, and recommended VS Code extensions.

Verified with Python 3.14.10 and successful Django system checks.

### Database Environments

- Standalone development: SQLite
- Docker development: PostgreSQL
- Automated testing: Temporary test databases
- GitHub Actions integration testing: PostgreSQL
- Production: Separate PostgreSQL database on AWS EC2

### Database Backups

Create a timestamped PostgreSQL backup:

    bash scripts/backup_db.sh

Database backups are stored in the backups/ directory,
which is excluded from version control.

Verification completed:

- Local PostgreSQL backup creation
- Automated backup script
- Restoration into a separate test database
- Verification of 24 restored migration records
- Production database backup
- Production backup archive inspection

### Redis Caching

Django uses Redis when REDIS_URL is configured.

Standalone development uses Django's local-memory cache.

Redis connectivity and cache read/write operations were
successfully verified inside Docker.

### Security

Security measures include:

- HTTPS encryption using Let's Encrypt
- HTTP-to-HTTPS redirection
- Automatic certificate renewal
- Secure session cookies
- Secure CSRF cookies
- Environment-based secret management
- Non-root Docker application user
- GitHub push protection
- Dependabot dependency monitoring
- CodeQL security scanning configuration
- Private database backups
- Restricted environment file permissions

### Production Deployment

Live application:

https://34.221.130.61/

Production runs on AWS EC2 using Ubuntu, Nginx,
Gunicorn, Django, and PostgreSQL.

Deployment command:

    bash deploy/deploy.sh -h 34.221.130.61 -i RSA.pem

The deployment script runs automated tests, applies migrations,
collects static files, restarts Gunicorn, and verifies HTTPS.

### Verification Results

- 126 automated tests passed locally
- 126 automated tests passed inside Docker
- PostgreSQL connection verified
- Redis cache verified
- Database backup and restoration tested
- DevContainer successfully launched
- Django system checks passed
- Database migrations verified
- HTTPS deployment successful
- Certificate renewal simulation successful

### Remaining Security Limitations

- HSTS subdomain and preload warnings remain because the
  application uses an IP address rather than a domain.
- Production SMTP configuration requires an email provider.
- CodeQL workflow execution requires GitHub verification.
- Operating system security updates remain pending.
- Production backup restoration has not yet been tested.


## Checkpoint 15 — Monitoring, Accessibility and Internationalization

### Application Health Monitoring

The application provides a health endpoint at:

https://34.221.130.61/health/

The endpoint verifies:

- Django application availability
- Database connectivity
- Cache read and write operations

Healthy responses return HTTP 200.
Unavailable dependencies return HTTP 503.

### Structured Logging and Error Tracking

Application requests are recorded using structured JSON logs.

Monitoring records include:

- Timestamp
- Request identifier
- HTTP method
- Application route
- HTTP status code
- Request duration
- Exception type when applicable

Custom monitoring records exclude submitted form data,
passwords, database credentials, and query strings.

Production logs can be reviewed using:

    sudo journalctl -u foodtrailer.service -n 50 --no-pager

### Automated Production Monitoring

GitHub Actions is configured to check production availability
approximately every 15 minutes.

Failed health checks create a GitHub issue alert.
Existing open monitoring alerts are checked to reduce duplicates.

Individual application errors are tracked in application logs.
Automated alerts currently focus on production availability.

### Internationalization

The application supports English and partial Spanish localization
through Django's internationalization framework.

Users can select their preferred language through
the shared navigation.

Spanish translations cover common navigation labels,
page headings, account controls, and application actions.

Translation catalogs are stored under:

    locale/es/LC_MESSAGES/

Translation generation:

    python scripts/setup_cp15_ui.py

Some forms, dynamic messages, and FAQ responses remain in English.

### Accessibility

Accessibility improvements include:

- Keyboard navigation
- Visible keyboard focus indicators
- Skip-to-content navigation
- Accessible language selection
- Reduced-motion support
- Escape-key support for the help widget
- Language identification for the English FAQ widget
- Mobile layout improvements

### Automated Accessibility Audits

The project uses Playwright and axe-core to perform
browser-based accessibility audits.

Audited pages include:

- Login
- Business registration
- Consultation request

Audits run at desktop and mobile viewport sizes.

GitHub Actions generates an accessibility-report.json artifact
containing violations and horizontal overflow results.

An automated audit does not establish full WCAG compliance.

### Additional Automated Testing

Checkpoint 15 introduces tests for:

- Health endpoint availability
- Cache failure handling
- Request identifiers
- HTTP method restrictions
- English language support
- Spanish language support
- Language switching

Final verification results are recorded after GitHub Actions
completes successfully.


## Final Portfolio Results

### Quality Assurance

| Verification | Result |
|---|---|
| Automated tests | 133 passed |
| Application code coverage | 86% |
| PostgreSQL integration tests | 3 passed |
| Django system checks | Passed |
| Ruff static analysis | Passed |
| Database migration checks | Passed |
| CodeQL security analysis | Passed |
| Accessibility scans | 6 completed |
| Detected accessibility violations | 0 |
| Production monitoring | Passed |

### Final Engineering Improvements

- Main branch protection and required CI checks
- Daily production PostgreSQL backups
- Approximately 14-day database backup retention
- Complete DevContainer configuration
- Structured JSON application logging
- Automated production health monitoring
- English and partial Spanish localization
- Desktop and mobile accessibility auditing

### Verification Evidence

- [Continuous Integration](https://github.com/YoussefBoise/Cs-408-Final-Project/actions/runs/48464482927)
- [CodeQL Security Analysis](https://github.com/YoussefBoise/Cs-408-Final-Project/actions/runs/48464482921)
- [Accessibility Audit](https://github.com/YoussefBoise/Cs-408-Final-Project/actions/runs/48464482847)
- [Production Monitoring](https://github.com/YoussefBoise/Cs-408-Final-Project/actions/runs/48464707985)
- [System Architecture](docs/architecture.md)

### Live Application

https://34.221.130.61/

### Known Limitations

- Production deployment is manually initiated.
- Spanish localization is partial.
- Automated accessibility audits cover selected public pages.
- Automated alerts monitor production availability.
- Off-site backups remain future work.
- Production uses an IP address rather than a domain.

### AI Assistance

OpenAI ChatGPT was used to assist with implementation,
code generation, debugging, and technical documentation.
