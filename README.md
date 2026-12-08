


# Food Trailer Management System

## Project Overview

The Food Trailer Management System is a full-stack web application developed for CS 408 at Boise State University.

I created this project to help food truck and food trailer owners manage different parts of their business from one website.

The application includes menu management, inventory tracking, event planning, sales and expenses, financial calculations, a business dashboard, and conditional search.

## Technology Stack

- Python
- Django 6.1.2
- PostgreSQL
- SQLite (standalone development)
- HTML and Django Templates
- Bootstrap 5.3.3
- Gunicorn
- Nginx
- AWS EC2 (Ubuntu Linux)
- Django's built-in testing framework

## Features

### Business Dashboard

The homepage provides an overview of business activity.

It displays:

- Total revenue
- Total expenses
- Estimated profit
- Upcoming events
- Upcoming application deadlines
- Low-stock inventory items
- Recent sales
- Recent expenses

Dashboard information is retrieved from the database.

### Menu Management

Users can:

- Add menu items
- View menu items and details
- Edit names, categories, prices, and availability
- Delete menu items
- View available and unavailable items

Items associated with existing sales cannot be deleted.

### Inventory Management

Users can:

- Add ingredients and supplies
- Edit inventory quantities
- Record measurement units and costs
- Configure low-stock thresholds
- Identify low-stock items
- Delete inventory records

Items are considered low stock when their quantity is less than or equal to their configured threshold.

### Event Management

Users can:

- Add upcoming events
- Record event locations and dates
- Record application deadlines and fees
- Update application statuses
- Add notes
- Edit and delete events

Supported application statuses include:

- Not Applied
- Applied
- Accepted
- Rejected
- Attending

### Sales Management

Users can:

- Add sales records
- Associate sales with menu items
- Associate sales with events when applicable
- Record quantities and prices
- Edit and delete sales

Revenue is calculated using the quantity sold and the recorded unit price.

### Expense Management

Users can:

- Record business expenses
- Select expense categories
- Record stores or vendors
- Record quantities and total amounts
- Associate expenses with events
- Edit and delete expense records

Categories include ingredients, event fees, supplies, fuel, equipment, repairs, permits, and other expenses.

### Financial Summary

The Financial Summary page calculates:

Total Revenue = Sum of Sale Quantities × Unit Prices

Estimated Profit = Total Revenue - Total Expenses

Financial reports can be viewed for:

- The entire business
- Individual events

Sales and expenses without an assigned event are included in business-wide calculations.

### Conditional Search

The Search page retrieves specific records using filters.

Supported searches include:

- Events by name, location, date, deadline, and application status
- Menu items by name, description, and category
- Inventory by name and category
- Expenses by description, store, category, and date

Searches support multiple relevant filters.

Invalid dates, invalid application statuses, and searches without applicable filters are handled with validation messages.

Search results are limited to 100 records.

## Project Structure

```text
Cs-408-Final-Project/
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
|
|-- deploy/
|   |-- setup-ec2.sh
|   |-- deploy.sh
|   |-- foodtrailer.service
|
|-- .env.example
|-- .gitignore
|-- manage.py
|-- requirements.txt
|-- start.sh
|-- README.md
```

## Local Installation

### Requirements

- Git
- Python 3.12 or newer
- Python virtual environment support
- Internet access for installing dependencies

PostgreSQL is optional for standalone local development.

### 1. Clone the Repository

```bash
git clone https://github.com/YoussefBoise/Cs-408-Final-Project.git
cd Cs-408-Final-Project
```

To run the submitted Checkpoint 7 version:

```bash
git checkout cp7
```

The cp7 tag must exist on GitHub before this command can be used.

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

The startup script creates a Python virtual environment, installs Python dependencies, applies migrations, and starts the Django development server.

When no `.env` file is present, the application uses SQLite for standalone development.

The application is available at:

http://127.0.0.1:8000/

Stop the server using Ctrl+C.

## PostgreSQL Configuration

The application also supports PostgreSQL for local development and production.

### 1. Install PostgreSQL

Install PostgreSQL and create a database and database user.

Example database values:

```text
Database: foodtrailer
Username: foodtrailer_user
```

Assign the database user a password and permission to access the database.

### 2. Configure Environment Variables

Copy `.env.example` to `.env`.

Update the file with your PostgreSQL credentials:

```dotenv
DB_NAME=foodtrailer
DB_USER=foodtrailer_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432

DJANGO_SECRET_KEY=your_generated_secret_key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Replace the example passwords and secret key with your own values.

Never commit `.env` or private SSH keys to GitHub.

When `DB_NAME` is configured, Django uses PostgreSQL instead of SQLite.

### 3. Apply Migrations

```bash
python manage.py migrate
```

Then start the application:

```bash
python manage.py runserver
```

## Automated Testing

The project includes automated tests using Django's built-in testing framework.

The tests cover:

- Database models
- Page loading
- Menu CRUD operations
- Inventory CRUD operations
- Event management
- Sales and expenses
- Form validation
- Low-stock detection
- Financial calculations
- Dashboard data
- Conditional search
- Invalid search input
- Shared navigation and form rendering

Run all tests:

```bash
python manage.py test
```

Checkpoint 7 local verification: 85 tests passed.

Check the Django configuration:

```bash
python manage.py check
```

Check for missing migrations:

```bash
python manage.py makemigrations --check
```

## AWS EC2 Deployment

The application is hosted on an Ubuntu AWS EC2 instance using Gunicorn, Nginx, PostgreSQL, and systemd.

Live application:

http://34.221.130.61/

### Deployment Scripts

The repository contains three Bash scripts.

#### start.sh

Starts the application for local development.

It creates a virtual environment, installs Python dependencies, applies migrations, and starts the Django development server.

#### deploy/setup-ec2.sh

Handles initial Ubuntu server configuration.

It installs and configures:

- Python and required system packages
- PostgreSQL packages
- Nginx
- Application directories
- The systemd service

The script configures Nginx to forward requests to Gunicorn.

Initial setup is performed using:

```bash
sudo bash deploy/setup-ec2.sh
```

This is normally run once when preparing a new server.

#### deploy/deploy.sh

Deploys application updates to the existing EC2 instance.

It:

1. Runs automated tests.
2. Transfers application files through SSH.
3. Installs Python dependencies.
4. Applies database migrations.
5. Collects static files.
6. Restarts Gunicorn through systemd.
7. Checks the live website.

Run from the project root:

```bash
bash deploy/deploy.sh -h 34.221.130.61 -i RSA.pem
```

The SSH key must be available at the specified path.

### Production Environment

The EC2 application directory is:

```text
/home/ubuntu/foodtrailer
```

The production `.env` file is stored in that directory.

Production settings should include:

```dotenv
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=34.221.130.61
```

A separate secret key and the production PostgreSQL credentials must also be configured.

### Verify the Application Service

Connect to the EC2 instance through SSH.

Check Gunicorn:

```bash
sudo systemctl status foodtrailer.service
```

Check Nginx:

```bash
sudo systemctl status nginx
```

Verify the service is enabled at startup:

```bash
sudo systemctl is-enabled foodtrailer.service
```

View recent application logs:

```bash
sudo journalctl -u foodtrailer.service -n 50 --no-pager
```

### Restart Verification

The systemd service is configured to start automatically when the EC2 instance boots.

To verify, reboot the instance during a maintenance window:

```bash
sudo reboot
```

After reconnecting, check the application service and confirm the live website loads without manually starting Gunicorn.

## Using the Application

1. Open the Dashboard to review business information.
2. Add menu items and inventory records.
3. Create events and update application statuses.
4. Record sales and expenses.
5. Open Financial Summary to review revenue and profit.
6. Use Search to retrieve records using specific criteria.

The application uses a shared Bootstrap layout, navigation bar, and footer throughout the website.

## Limitations

- Estimated profit includes only recorded sales and expenses.
- Inventory quantities are managed manually; sales do not automatically deduct inventory.
- Search results are limited to 100 records.
- The application does not process customer payments.
- The initial application does not include separate business-owner accounts or tenant isolation.

## Author

Youssef Ebed

CS 408 – Full Stack Web Development

Boise State University

Fall 2026


## Aladdin's BMS – CS 471 Portfolio Project

Aladdin's BMS expands my original Food Trailer Management System into business management software for multiple businesses.

### Development Roadmap

- Checkpoint 8: GitHub workflow and project organization
- Checkpoint 9: Authentication and business accounts
- Checkpoint 10: Payment methods and customer support
- Checkpoint 11: Employee management and payroll
- Checkpoint 12: Financial charts and expense reports
- Checkpoint 13: Automated testing and CI/CD
- Checkpoint 14: Docker, database backups, and security
- Checkpoint 15: Monitoring, accessibility, and extra credit
- Checkpoint 16: Final testing and portfolio presentation

### Development Workflow

Each checkpoint is tracked using GitHub Issues.
Changes are developed on feature branches and submitted through pull requests before merging into main.

### Current Status

Checkpoints 1–7 are complete.
Checkpoint 8 is in progress.
Checkpoints 9–16 are planned.

## Checkpoint 9 – Business Authentication

Aladdin's BMS now supports business accounts and role-based access.

### Features

- Secure user registration, login, and logout
- Business registration and setup
- Business profile and settings management
- Owner, Manager, and Employee roles
- Business-specific menu, inventory, events, sales, and expenses
- Restricted financial reports
- Team membership management
- Automated authentication and data-isolation testing

### Permissions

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

### Existing Data

Records created before Checkpoint 9 are retained but initially
unassigned to a business.

Preview the records before assigning them:

    python manage.py assign_legacy_business --username YOUR_USERNAME

After verifying the business and record counts, back up the
database and assign the records:

    python manage.py assign_legacy_business --username YOUR_USERNAME --apply

Only assign records when they all belong to the selected business.

### Tests

    python manage.py check
    python manage.py test
    python manage.py makemigrations --check

Do not deploy until authorization, data isolation, migrations,
and production security settings have been verified.

## Checkpoint 10 – Payment Methods and Customer Support

### Payment Tracking

Sales support:
- Cash
- Venmo
- Square
- Other

Square payments are recorded manually; the application
does not process payments.

Existing sales retain their data and receive the payment
method "Unspecified (legacy)" until updated.

### Consultation and Quotes

Visitors can submit consultation and pricing quote requests
without an account.

Requests are saved to the database and reviewed in Django Admin.
Email notifications are not yet automated.

### Help Chat

A basic FAQ chat is available on the website.

It answers preset questions about payments, accounts,
permissions, and consultations. It is not a live chat
or AI assistant.

### Support Contact

Set APP_SUPPORT_EMAIL in the environment to display
a public support email on the login and request pages.

### Testing

    python manage.py check
    python manage.py test
    python manage.py makemigrations --check