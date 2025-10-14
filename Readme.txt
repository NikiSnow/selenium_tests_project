# Selenium Tests Project for OpenCart Demo

This project contains automated tests for the OpenCart demo website (https://demo-opencart.ru/) using Selenium WebDriver and Pytest. Tests cover login, registration, and search functionalities. The project follows best practices: Page Object Model (POM) for page interactions, grouped tests by functional areas, and utilities for common actions.

## Project Structure
- **pages/**: Page Object classes for each page (login, register, search).
- **tests/**: Test files grouped by functional area (login, register, search).
- **utils/**: Helper functions (e.g., input validation).
- **drivers/**: Browser drivers (download ChromeDriver from https://chromedriver.chromium.org/downloads and place here).
- **conftest.py**: Pytest fixtures (e.g., shared WebDriver).
- **pytest.ini**: Pytest configuration (markers for test groups).
- **requirements.txt**: Dependencies.
- **README.md**: This file.

## Prerequisites
- Python 3.10+
- Chrome browser (matching ChromeDriver version).

## Installation
1. Clone the repository:
   

git clone <repo-url>
cd selenium_tests_project
2. Install dependencies:
pip install -r requirements.txt
3. Download ChromeDriver (matching your Chrome version) and place it in `drivers/`. Add the folder to your PATH if needed.

## Running Tests
- Run all tests with verbose output and HTML report:
pytest -v --html=report.html
- Run specific group (e.g., login tests):
pytest -m register
## Test Descriptions
- **Login**: Checks successful and failed login.
- **Registration**: Checks successful registration and duplicate email error.
- **Search**: Checks valid search results and no-results behavior.

## Reporting
- HTML report generated at `report.html` (open in browser).
- For Allure reports (if installed): `pytest --alluredir=allure-results`, then `allure serve allure-results`.

## Troubleshooting
- Ensure ChromeDriver matches Chrome version.
- If inputs fail, check network or add delays in helpers.py.
- Logs are in console (INFO level).