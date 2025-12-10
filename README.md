# SauceDemo Test Automation Framework v2 🧪

This project represents a significant milestone in my test automation journey. It is the **second iteration** of my SauceDemo testing project, evolved from simple procedural scripts to a structured Object-Oriented framework.

## 💡 Context & Evolution

This repository documents my transition from basic scripting to professional framework architecture:

* **v1 (Legacy):** My initial approach used basic functions and linear execution. It was functional but harder to scale.
* **v2 (Current):** This is a complete **rewrite using Object-Oriented Programming (OOP)**. It is my **first project utilizing Pytest**, focusing on modularity, maintainability, and best practices.

## 🚀 Key Features

* **Page Object Model (POM):** Separation of test logic (tests) from the UI details (pages).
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

The project follows a standard POM structure:

* `pages/` - Contains Page Classes (e.g., `LoginPage`, `InventoryPage`) with locators and interaction methods.
* `tests/` - Contains the actual test scripts using Pytest.
* `conftest.py` - Manages browser fixtures and configuration.

## 📋 Scenarios Covered

* Successful login with standard user.
* Adding multiple items to the cart.
* Verifying cart contents.
* Completing the checkout process.
* Verifying the "Thank You" order confirmation.

---
*Created as part of my learning path to master Test Automation.*
