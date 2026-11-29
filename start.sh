
#!/usr/bin/env bash
set -euo pipefail

# Always run from the project root.
cd "$(dirname "$0")"

echo "======================================="
echo " Food Trailer Management System"
echo " Local Startup"
echo "======================================="

# Find Python 3.12 or newer.
find_python() {
    for candidate in python3 python; do
        if command -v "$candidate" >/dev/null 2>&1; then
            if "$candidate" -c \
                'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' \
                >/dev/null 2>&1; then
                echo "$candidate"
                return 0
            fi
        fi
    done

    return 1
}

# Install Ubuntu Python packages if necessary.
install_ubuntu_python() {
    if ! command -v apt-get >/dev/null 2>&1; then
        echo "ERROR: Install Python 3.12+ and venv manually."
        exit 1
    fi

    echo "Installing Python dependencies on Ubuntu..."

    if [ "$(id -u)" -eq 0 ]; then
        apt-get update
        DEBIAN_FRONTEND=noninteractive apt-get install -y \
            python3 python3-venv python3-pip
    else
        if ! command -v sudo >/dev/null 2>&1; then
            echo "ERROR: sudo is required to install Python."
            exit 1
        fi

        sudo apt-get update
        sudo apt-get install -y \
            python3 python3-venv python3-pip
    fi
}

PYTHON_BIN="$(find_python || true)"

if [ -z "$PYTHON_BIN" ]; then
    install_ubuntu_python
    PYTHON_BIN="$(find_python || true)"
fi

if [ -z "$PYTHON_BIN" ]; then
    echo "ERROR: Python 3.12 or newer is required."
    exit 1
fi

echo "Python detected:"
"$PYTHON_BIN" --version

# Create the virtual environment.
if [ ! -f ".venv/bin/python" ] &&
   [ ! -f ".venv/Scripts/python.exe" ]; then

    echo "Creating virtual environment..."

    if ! "$PYTHON_BIN" -m venv .venv; then
        echo "Virtual environment creation failed."

        if command -v apt-get >/dev/null 2>&1; then
            install_ubuntu_python
            "$PYTHON_BIN" -m venv .venv
        else
            echo "ERROR: Install Python virtual environment support."
            exit 1
        fi
    fi
fi

# Locate the virtual environment Python.
if [ -f ".venv/bin/python" ]; then
    PYTHON=".venv/bin/python"
elif [ -f ".venv/Scripts/python.exe" ]; then
    PYTHON=".venv/Scripts/python.exe"
else
    echo "ERROR: Virtual environment was not created."
    exit 1
fi

# Install application requirements.
echo "Installing application dependencies..."

"$PYTHON" -m pip install \
    --disable-pip-version-check \
    -r requirements.txt

# Standalone configuration.
if [ ! -f ".env" ]; then
    echo "No .env found."
    echo "Using standalone development configuration."

    export DJANGO_SECRET_KEY="$(
        "$PYTHON" -c \
        'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
    )"

    export DJANGO_DEBUG=True
    export DJANGO_ALLOWED_HOSTS="127.0.0.1,localhost"
else
    echo "Using environment configuration from .env."
fi

# Verify Django configuration.
echo "Checking Django configuration..."
"$PYTHON" manage.py check

# Prepare the database.
echo "Applying database migrations..."
"$PYTHON" manage.py migrate --noinput

# Start the application.
echo ""
echo "======================================="
echo " Application ready"
echo " http://127.0.0.1:8000/"
echo " Press Ctrl+C to stop."
echo "======================================="

"$PYTHON" manage.py runserver 0.0.0.0:8000
