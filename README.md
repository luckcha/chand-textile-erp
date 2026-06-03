# Chand Textile ERP

A full-stack ERP (Enterprise Resource Planning) system developed for textile businesses to manage inventory, customers, suppliers, sales, purchases, and business reports through a centralized dashboard.

## Overview

Chand Textile ERP is designed to simplify day-to-day textile business operations by providing inventory tracking, sales management, purchase management, customer records, supplier management, and business reporting in a single platform.

The system is built using Django REST Framework for the backend and React for the frontend, providing a responsive and modern user experience.

---

## Key Features

### Dashboard

* Business Overview Dashboard
* Total Products
* Total Customers
* Total Suppliers
* Total Sales
* Total Purchases
* Inventory Value Tracking
* Monthly Sales Analytics
* Recent Sales Activity
* Low Stock Alerts

### Product Management

* Product Catalog Management
* SKU Management
* Product Color Tracking
* Buy Price Management
* Sell Price Management
* Current Stock Tracking

### Customer Management

* Customer Records
* Mobile Number Management
* Email Management
* GST Information
* Address Management
* City & State Information

### Supplier Management

* Supplier Database
* Contact Information
* Purchase History Tracking

### Sales Management

* Invoice Generation
* Customer-Based Sales
* Multi-Product Sales
* GST Calculation
* Automatic Stock Deduction
* Sales History

### Purchase Management

* Supplier-Based Purchases
* Inventory Restocking
* Automatic Stock Updates
* Purchase Tracking

### Inventory Management

* Real-Time Stock Monitoring
* Stock In Transactions
* Stock Out Transactions
* Inventory Valuation
* Low Stock Monitoring

### Reporting System

* Sales Report
* Profit Report
* Stock Report
* Monthly Sales Report
* Inventory Value Report

---

## Technology Stack

### Backend

* Python
* Django
* Django REST Framework
* SQLite Database

### Frontend

* React
* Vite
* Tailwind CSS
* Axios
* React Router DOM
* Recharts
* Framer Motion

---

## System Architecture

```text
Frontend (React + Tailwind CSS)
            │
            ▼
REST API (Django REST Framework)
            │
            ▼
SQLite Database
```

---

## Project Structure

```text
chand-textile-erp/

├── backend/
│   ├── apps/
│   │   ├── dashboard/
│   │   ├── products/
│   │   ├── suppliers/
│   │   ├── sales/
│   │   ├── purchases/
│   │   └── reports/
│   │
│   ├── config/
│   └── manage.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── services/
│   │   └── assets/
│   │
│   └── package.json
│
├── README.md
└── .gitignore
```

---

## Available Reports

### Sales Report

Provides:

* Total Sales
* Total Revenue
* Invoice List
* Customer Sales Data

### Profit Report

Provides:

* Revenue Analysis
* Cost Analysis
* Product-Wise Profit Calculation
* Overall Profit Summary

### Stock Report

Provides:

* Current Inventory Status
* Stock Valuation
* Product Stock Details

---

## API Endpoints

### Products

```http
GET /api/products/
GET /api/products/{id}/
```

### Sales

```http
POST /api/sales/create-invoice/
```

### Purchases

```http
POST /api/purchases/create-purchase/
```

### Dashboard

```http
GET /api/dashboard/
```

### Reports

```http
GET /api/reports/sales/
GET /api/reports/profit/
GET /api/reports/stock/
GET /api/reports/recent-sales/
GET /api/reports/low-stock/
GET /api/reports/monthly-sales/
```

---

## Installation

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py makemigrations

python manage.py migrate

python manage.py runserver
```

Backend Server:

```text
http://127.0.0.1:8000
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend Server:

```text
http://localhost:5173
```

---

## Business Benefits

* Centralized Business Management
* Accurate Inventory Tracking
* Faster Sales Processing
* Purchase Monitoring
* Revenue Visibility
* Profit Analysis
* Low Stock Notifications
* Improved Operational Efficiency

---

## Author

**Lucky Choudhary**

Textile ERP Management System developed using Django REST Framework and React.
