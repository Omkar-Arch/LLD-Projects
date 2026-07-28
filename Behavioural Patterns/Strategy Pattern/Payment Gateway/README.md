# Payment Gateway using Strategy Design Pattern

## 📖 Overview

This project demonstrates the **Strategy Design Pattern** by implementing a simple payment gateway that supports multiple payment methods. The payment algorithm can be changed dynamically at runtime without modifying the client code.

The **PaymentService** acts as the **Context**, while different payment methods such as **Credit Card**, **UPI**, and **Net Banking** act as interchangeable **Strategies**.

This project is part of my **LLD-Projects** repository, where I implement **Gang of Four (GoF) Design Patterns** through practical Python projects.

---

## 🎯 Problem Statement

Design a payment gateway that:

- Supports multiple payment methods.
- Allows switching payment methods at runtime.
- Follows the Open/Closed Principle.
- Eliminates conditional (`if-else`) logic for selecting payment methods.
- Demonstrates loose coupling between the client and payment algorithms.

---

## 🏗️ Design Pattern Used

**Strategy Design Pattern (Behavioral)**

The Strategy Pattern defines a family of algorithms, encapsulates each one, and makes them interchangeable so that the algorithm can vary independently from the client that uses it.

---

## 👥 GoF Roles

| Role | Class |
|------|-------|
| Context | `PaymentService` |
| Strategy | `PaymentStrategy` |
| Concrete Strategy | `CreditCardPayment` |
| Concrete Strategy | `UpiPayment` |
| Concrete Strategy | `NetBankingPayment` |
| Client | `main.py` |

---

## ✨ Features

- Dynamic payment method selection
- Runtime strategy switching
- Supports Credit Card payments
- Supports UPI payments
- Supports Net Banking payments
- Demonstrates loose coupling
- Easy to extend with new payment methods

---

## 📂 Project Structure

```text
Payment_Gateway/

├── payment_strategy.py
├── payment_service.py
├── credit_card.py
├── upi.py
├── net_banking.py
├── main.py
├── uml_diagram.png
├── output_screenshot.png
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd Payment_Gateway
```

Run the application:

```bash
python main.py
```

---

## 🧪 Sample Output

```text
===== Credit Card =====
Paying ₹500 using Credit Card.

===== UPI =====
Paying ₹250 using UPI.

===== Net Banking =====
Paying ₹1000 using Net Banking.
```

---

## 📈 Future Improvements

- Add Wallet Payment strategy
- Add PayPal payment strategy
- Add Cryptocurrency payment strategy
- Payment validation
- Transaction history
- Payment receipts
- Retry mechanism for failed payments

---

## 📚 Concepts Practiced

- Strategy Design Pattern
- Object-Oriented Programming (OOP)
- Runtime Polymorphism
- Abstraction
- Composition
- SOLID Principles
- Open/Closed Principle (OCP)

---

## 📄 License

This project is licensed under the MIT License.