# 💰 Production Personal Expense Tracker

A full-stack, production-quality Personal Expense Tracker built with Python 3.13 FastAPI, Motor (MongoDB Async), Redis, JWT Authentication, Google Drive API Receipt Backups, SMTP Email OTP, and a React (Vite) + Tailwind CSS Frontend.

---

## 🌟 Features

- 🔐 **Passwordless OTP Authentication**: Secure 6-digit email OTP generation, 5-minute TTL, rate-limiting & 60-second cooldown powered by Redis.
- ⚡ **Redis Session & Total Caching**: JWT tokens stored in Redis for instant session validation and monthly expense sum caching (`expense_total:{user_id}:{month}`).
- ☁️ **Google Drive Synchronization**: Every uploaded receipt (JPG, PNG, PDF up to 10MB) is synced to a dedicated `"Expense Tracker"` folder on Google Drive. View & download links are saved in MongoDB. Deleting an expense automatically removes the receipt from Google Drive.
- 📊 **Interactive Analytics & Dashboard**: Month dropdown filters, stats cards, Recharts category breakdown pie chart, monthly category spending bar chart, search filter, and sorting (Newest, Oldest, Highest, Lowest).
- 📑 **Export Reports**: Export filtered expenses to formatted **CSV** or styled **PDF** reports.
- 🌓 **Dark Mode Support**: Seamless toggle between modern light and dark themes using Tailwind CSS.
- 🐳 **Full Docker Support**: Ready to launch containerized MongoDB, Redis, FastAPI Backend, and React Nginx Frontend via `docker-compose`.

---

## 🏗️ Architecture & Technology Stack

### **Backend**
* **Python 3.13** & **FastAPI**
* **MongoDB Motor Async Driver** (Indexed collections: `users`, `expenses`, `otp` TTL)
* **Redis** (Session validation, monthly totals cache, rate limiting, OTP cooldown)
* **Google Drive API** (Google Service Account auth & receipt storage)
* **Pydantic V2** & **Settings**
* **PyJWT** & **Async SMTP Email (`aiosmtplib`)**
* **ReportLab** (PDF export)

### **Frontend**
* **React 18** & **Vite**
* **React Router v6**
* **Axios** (With token attachment & 401 interceptors)
* **Context API** (Auth, Expense, Theme state)
* **Tailwind CSS** & **Lucide Icons**
* **Recharts**

---

## 📁 Directory Structure

```
expense-tracker/
├── backend/
│   ├── app/
│   │   ├── api/v1/
│   │   │   └── endpoints/        # Auth, Users, Expenses, Files API routes
│   │   ├── auth/                 # JWT token & Redis session handlers
│   │   ├── config/               # Pydantic Settings
│   │   ├── core/                 # Exceptions, Custom Logging
│   │   ├── database/             # MongoDB Motor & Redis managers
│   │   ├── dependencies/         # DB & Auth injection dependencies
│   │   ├── middleware/           # Unified JSON error envelope middleware
│   │   ├── models/               # User, Expense, OTP database models
│   │   ├── repositories/         # UserRepo, OTPRepo, ExpenseRepo
│   │   ├── schemas/              # Pydantic schemas for request/response
│   │   ├── services/             # AuthService, OTPService, ExpenseService, GDriveService, EmailService
│   │   ├── utils/                # Receipt validators, PDF/CSV generators
│   │   └── main.py               # FastAPI entrypoint & Lifespan
│   ├── tests/                    # Pytest test suite
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/           # Navbar, Sidebar, ExpenseTable, StatsCards, Charts, Modals, Upload
│   │   ├── context/              # AuthContext, ExpenseContext, ThemeContext
│   │   ├── pages/                # Register, Login, OTP Verification, Dashboard, Profile, 404
│   │   ├── services/             # Axios API, AuthService, ExpenseService
│   │   ├── utils/                # Currency, Date formatters, File Export utilities
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## ⚙️ Environment Variables

Copy `.env.example` to `.env` inside the root or backend folder:

```env
# Backend Environment Variables
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=expense_tracker_db
JWT_SECRET=super_secret_jwt_key_change_in_production_32bytes_min
JWT_ALGORITHM=HS256
JWT_EXPIRE=86400
REDIS_HOST=localhost
REDIS_PORT=6379

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_app_password

GOOGLE_DRIVE_FOLDER_ID=your_google_drive_folder_id
GOOGLE_SERVICE_ACCOUNT_JSON={"type":"service_account","project_id":"sample"}

# Frontend Environment Variables
VITE_API_URL=http://localhost:8000
```

---

## 🚀 Quick Start with Docker

Launch MongoDB, Redis, FastAPI Backend, and React Frontend in containers:

```bash
docker-compose up --build -d
```

- **Frontend**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000`
- **Swagger Docs**: `http://localhost:8000/api/v1/openapi.json`

---

## 💻 Manual Local Installation

### **1. Start MongoDB & Redis**
Ensure MongoDB (`27017`) and Redis (`6379`) are running locally or via Docker.

### **2. Setup & Run Backend**
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### **3. Setup & Run Frontend**
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173` or `http://localhost:3000` in your browser.

---

## 🧪 Running Pytest Tests

```bash
cd backend
pytest tests/
```

---

## 📡 Key API Specification

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| `POST` | `/api/v1/auth/register` | Initiate OTP registration | ❌ |
| `POST` | `/api/v1/auth/register/verify` | Verify registration OTP & create user | ❌ |
| `POST` | `/api/v1/auth/login` | Initiate login OTP | ❌ |
| `POST` | `/api/v1/auth/login/verify` | Verify login OTP & retrieve JWT token | ❌ |
| `POST` | `/api/v1/auth/logout` | Terminate session in Redis | ✅ |
| `GET` | `/api/v1/users/me` | Fetch user profile & current month total | ✅ |
| `POST` | `/api/v1/expenses` | Add new expense with receipt upload | ✅ |
| `GET` | `/api/v1/expenses` | List expenses (month, category, search, pagination) | ✅ |
| `GET` | `/api/v1/expenses/total` | Get monthly total & category breakdown (Redis) | ✅ |
| `DELETE` | `/api/v1/expenses/{id}` | Delete expense & Google Drive receipt file | ✅ |
| `GET` | `/api/v1/expenses/export/csv` | Download expenses CSV report | ✅ |
| `GET` | `/api/v1/expenses/export/pdf` | Download expenses PDF report | ✅ |
| `GET` | `/api/v1/files/{expense_id}` | Preview receipt image/PDF | ❌/✅ |
| `GET` | `/api/v1/files/download/{expense_id}` | Download raw receipt document | ❌/✅ |

---

## 🔮 Future Improvements

1. Multi-currency converter support (USD, EUR, GBP, INR).
2. AI OCR parsing for automatic receipt amount and date extraction.
3. Budget limit alert notifications when monthly spending threshold is exceeded.
