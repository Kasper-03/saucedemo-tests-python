# SauceDemo Test Automation Framework v2 🧪

This project represents a significant milestone in my test automation journey. It is the **second iteration** of my SauceDemo testing project, evolved from simple procedural scripts to a structured Object-Oriented framework.

## 💡 Context & Evolution

This repository documents my transition from basic scripting to professional framework architecture:

* **v1 (Legacy):** My initial approach used basic functions and linear execution. It was functional but harder to scale.
* **v2 (Current):** This is a complete **rewrite using Object-Oriented Programming (OOP)**. It is my **first project utilizing Pytest**, focusing on modularity, maintainability, and best practices.

## 🚀 Key Features

* **Page Object Model (POM):** Separation of test logic from the UI details using dedicated classes.
* **Pytest Framework:** Utilizes robust fixtures (`conftest.py`) for setup/teardown and advanced assertions.
* **Object-Oriented Design:** Uses classes and methods to represent web pages, making the code reusable and clean.
* **Explicit Waits:** Replaced hardcoded sleeps with `WebDriverWait` for stable and fast execution.
* **Type Hinting:** Code includes Python type hints for better readability.

## 🛠️ Tech Stack

* **Python 3.x**
* **Selenium 4**
* **Pytest** (Test Runner & Assertions)
* **Page Object Model** (Design Pattern)

## 📂 Project Structure

The project implements the Page Object Model pattern:

* `classes.py` - Contains Page Classes (e.g., `LoginPage`, `InventoryPage`) that encapsulate locators and page interactions.
* `test_E2E.py` - Contains the End-to-End test scenarios executed by Pytest.
* `conftest.py` - Manages browser fixtures (setup/teardown) and configuration.
* `config.py` - Stores configuration variables (URLs, credentials).

## 📋 Scenarios Covered

* Successful login with standard user.
* Adding multiple items to the cart.
* Verifying cart contents.
* Completing the checkout process.
* Verifying the "Thank You" order confirmation.

## ⚙️ How to Run

You need to have `pytest`, `selenium`, and `webdriver-manager` installed.

To run the tests, simply execute:

```bash
pytest

