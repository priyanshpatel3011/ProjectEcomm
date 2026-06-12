# 🍔 EATS: Premium Delivery

A modern, high-contrast, premium e-commerce food delivery platform built with Django, HTMX, and Tailwind CSS. 

This project was built to demonstrate architectural rigor, clean design, and transactional safety in Python/Django web applications.

## 🚀 Key Features
- **Atomic Transactions:** Checkout processes are completely safe. If a payment gateway fails or the server drops, no corrupted orders or orphaned carts are created.
- **Robust Order History:** Employs an `OrderItem` paradigm that snapshots product prices and metadata at the time of purchase, preventing historical data from shifting if prices are updated.
- **Inventory Safe:** Automatically decrements physical stock upon purchase.
- **Vibe Shift UI:** Dark mode, glassmorphism, and massive typography via Tailwind CSS, designed for high conversion.

## 🛠 Tech Stack
- **Backend:** Django 5.1, Python 3
- **Database:** MySQL (Configured via PyMySQL for easy local setup)
- **Frontend:** HTMX, Alpine.js, Tailwind CSS
- **Payments:** Razorpay API Integration

## ⚙️ Local Development Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/project-ecomm.git
cd project-ecomm
```

### 2. Set Up the Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Database Configuration (MySQL)
This project requires MySQL. Ensure you have a MySQL server running locally.
1. Create a database: `CREATE DATABASE foodshop_db;`
2. Navigate to the `foodshop` directory.
3. Create a `.env` file in the `foodshop/` directory:
```ini
DB_NAME=foodshop_db
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=3306

SECRET_KEY='your-secure-key'
DEBUG=True

RAZORPAY_KEY_ID=your_key_id
RAZORPAY_KEY_SECRET=your_key_secret
```

### 4. Run Migrations & Tests
Navigate to the `foodshop` directory containing `manage.py`:
```bash
python manage.py makemigrations
python manage.py migrate

# Run the test suite
python manage.py test
```

### 5. Start the Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` to explore the application.
