# Playwright Python UI Automation Framework

## Features
- Cross-browser testing (Chromium, Firefox, WebKit)
- Parallel test execution
- Cross-platform support (Windows, macOS, Linux)
- Scalable and modular design

## Setup

1. **Install Python (>=3.8)**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Running Tests

- **Run all tests in parallel:**
  ```bash
  pytest -n auto --browser chromium firefox webkit
  ```

- **Specify browsers:**
  ```bash
  pytest --browser chromium
  ```

## Folder Structure

- `tests/` - Test cases
- `pages/` - Page Object Models
- `utils/` - Utilities and fixtures
- `conftest.py` - Pytest configuration

## Best Practices

- Use Page Object Model for maintainability.
- Keep tests independent and atomic.
- Use fixtures for setup/teardown.
````

</file>

---

### /Users/shazebkhan/Workspace/Playwright/requirements.txt

Add required dependencies for Playwright and Pytest.

<file>
```text
// filepath: /Users/shazebkhan/Workspace/Playwright/requirements.txt
pytest
pytest-xdist
playwright
pytest-playwright

