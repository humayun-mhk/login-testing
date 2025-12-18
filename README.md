# Login Testing System

Professional login authentication system with comprehensive unit and integration tests.

## Features
✅ User authentication with validation
✅ Account locking mechanism
✅ 6+ test cases (4 positive, 2 negative)
✅ Unit and integration tests
✅ Professional documentation

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone repository**
```bash
git clone https://github.com/YOUR_USERNAME/login-testing-system.git
cd login-testing-system
```

2. **Create virtual environment**
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run with verbose output
```bash
pytest -v
```

### Run specific test file
```bash
pytest tests/unit/test_login.py -v
```

### Run with coverage report
```bash
pytest --cov=src tests/
```

### Run only positive tests
```bash
pytest tests/unit/test_login.py::TestLoginPositive -v
```

### Run only negative tests
```bash
pytest tests/unit/test_login.py::TestLoginNegative -v
```

## Project Structure