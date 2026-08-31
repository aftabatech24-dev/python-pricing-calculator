# 🏷️ Python Dynamic Pricing Calculator

A Python utility that dynamically calculates multi-tier product pricing schedules—including **Market Price (MP)**, **Selling Price (SP)**, **Discounted Price (DP)**, and **Special Promotional Price (Special SP)**—based on company discount policies and supplier relationships. Encapsulated using Object-Oriented Programming (OOP) for scalability and clean data handling.

## 🚀 Features

* **Multi-Tier Discount Engine:** Calculates tiered pricing logic dynamically based on company discount rules (20% for direct suppliers vs. 15% for third-party distributors).
* **Special Event Discounts:** Automatically applies seasonal/special day promotional discounts (50% off base selling price).
* **Supplier Delegation:** Handles nested company-to-supplier relations (Company C routing through Suppliers A or B).
* **Modular OOP Architecture:** Clean separation of inputs, business logic, and output formatting.

## 🧠 Python & Math Concepts Applied

* **Object-Oriented Programming (OOP):** Encapsulates pricing logic inside a `PriceCalculator` class with clear instance methods.
* **Dictionary Iteration:** Accesses product catalogs and base prices using key-value `.items()` loops.
* **Pricing Math & Logic:**
  * $\text{Selling Price (SP)} = \text{Market Price (MP)} \times 2.5$
  * $\text{Discounted Price (DP)} = \text{SP} \times \text{Discount Rate}$
  * $\text{Special SP} = \text{SP} \times 0.50$
* **Validation & Exception Handling:** Safely manages invalid user inputs using custom `ValueError` exceptions.

## 💻 How to Run

1. Clone this repository:
   ```bash
   git clone [https://github.com/your-username/python-pricing-calculator.git](https://github.com/your-username/python-pricing-calculator.git)
