# Tradie Quote SaaS

A comprehensive Software-as-a-Service platform designed for trade professionals to manage and generate quotations efficiently.

## 📋 Project Overview

Tradie Quote SaaS is a full-stack application that enables trade professionals (tradies) to create, manage, and send professional quotations to clients. The platform streamlines the quoting process with an intuitive interface and powerful backend capabilities.

## 🏗️ Architecture

The project is structured as a monorepo with separate frontend and backend applications:

### Frontend (`/frontend`)
- **Framework**: Next.js (React)
- **Build Tool**: Node.js/npm
- **Purpose**: User interface for creating and managing quotations

### Backend (`/backend`)
- **Framework**: Django (Python)
- **Purpose**: API server and business logic for quote management

## 🚀 Getting Started

### Prerequisites
- Node.js (v16 or higher)
- Python (v3.8 or higher)
- npm or yarn
- pip

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:3000`

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The backend API will be available at `http://localhost:8000`

## 📁 Project Structure

```
tradie-quote-saas/
├── frontend/
│   ├── app/              # Next.js app directory
│   ├── components/       # React components
│   ├── public/          # Static assets
│   ├── package.json     # Frontend dependencies
│   └── next.config.mjs  # Next.js configuration
├── backend/
│   ├── manage.py        # Django management script
│   ├── requirements.txt # Python dependencies
│   ├── .env            # Environment variables
│   └── db.sqlite3      # SQLite database
└── README.md           # This file
```

## 🛠️ Tech Stack

### Frontend
- Next.js 14+
- React
- JavaScript/JSX
- CSS/Tailwind (or other styling)

### Backend
- Django 4+
- Python 3.8+
- SQLite (default database)
- Django REST Framework (for API)

## 📝 Features

- Create and manage quotations
- Client management
- Quote templates
- Professional quote generation
- Quote tracking and history

## 🔐 Environment Configuration

### Frontend
Check `frontend/` for any `.env.local` requirements

### Backend
Create a `.env` file in the backend directory with necessary configuration:
```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 📚 Documentation

- Frontend: See `frontend/README.md` for frontend-specific documentation
- Backend: See backend documentation (if available)

## 🤝 Contributing

We welcome contributions! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is provided as-is for development and educational purposes.

## 💬 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Happy Trading!** 🔧
