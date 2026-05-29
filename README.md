# 🍽️ Canteen Management System

A web-based Canteen Management System developed using Flask to streamline food ordering, token management, faculty priority service, billing, and administrative operations within a university environment.

---

## 📌 Overview

Traditional university canteens often suffer from long queues, inefficient order handling, and a lack of transparency regarding waiting times. This project addresses these challenges through a digital ordering platform featuring:

* Online food ordering
* Priority-based queue management
* Real-time token tracking
* Estimated waiting time (ETA)
* Faculty billing system
* Administrative dashboard

---

## ✨ Features

### 👨‍🎓 Student Module

* Secure login and authentication
* Browse available menu items
* Add items to cart
* Wallet-based payment
* Place food orders
* View current serving token
* Track personal token and ETA

### 👨‍🏫 Faculty Module

* Faculty priority queue
* Separate faculty cart system
* Wallet payment option
* Monthly billing option
* Delivery location selection
* Invoice history
* PDF invoice generation
* Token and ETA tracking

### 👨‍💼 Admin Module

* Menu management
* Add, update, and remove food items
* Open/close ordering system
* Recharge user wallets
* View and monitor orders
* Manual token advancement
* Sales reporting
* Queue control dashboard

---

## 🎟️ Queue Management System

The system implements a priority-based token queue:

1. Faculty orders receive priority.
2. Student orders are processed in First-Come-First-Serve (FCFS) order.
3. Estimated waiting time is calculated using:

ETA = Number of Orders Ahead × 5 Minutes

4. Administrators manually move to the next token when an order has been served.

---

## 🏗️ System Architecture

### Backend

* Python
* Flask
* Flask-Login
* Flask-SQLAlchemy

### Frontend

* HTML5
* CSS3
* JavaScript

### Database

* SQLite

### Additional Libraries

* ReportLab (PDF Invoice Generation)
* Werkzeug (Authentication & Security)

---

## 🗄️ Database Entities

The system uses the following primary entities:

* User
* MenuItem
* Order
* OrderItem
* FacultyProfile
* Invoice
* SystemConfig

---

## 📊 Function Point Analysis

| Component                     | Count |
| ----------------------------- | ----- |
| Transaction Functions UFP     | 36    |
| Data Functions UFP            | 48    |
| Total UFP                     | 84    |
| Value Adjustment Factor (VAF) | 1.03  |
| Final Function Points         | 87    |

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/safaetX/canteen-management-system-project.git
cd canteen-management-system-project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔐 Demo Credentials

### Student

```text
Username: student
Password: 1234
```

### Faculty

```text
Username: faculty
Password: 1234
```

### Admin

```text
Username: admin
Password: admin
```

---

## 📂 Project Structure

```text
├── app.py
├── models/
├── routes/
├── templates/
├── static/
│   ├── css/
│   └── js/
├── extensions.py
├── requirements.txt
└── README.md
```

---

## 🔮 Future Enhancements

* Real-time token updates using WebSockets
* Online payment gateway integration
* Mobile application support
* Email/SMS notifications
* Advanced analytics dashboard
* Multi-canteen support

---

## 🎯 Academic Purpose

This project was developed as part of a Software Engineering / Software Project course to demonstrate:

* Requirement Analysis
* Database Design
* Function Point Estimation
* Web Application Development
* Authentication & Authorization
* Queue Management Algorithms
* Software Architecture Principles

---

## 👨‍💻 Developer

**Md Safaet**

Department of Computer Science & Engineering

---

## 📄 License

This project is developed for educational and academic purposes.
