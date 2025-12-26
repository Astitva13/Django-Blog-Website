# 📝 Django Blog Website

A full-stack **Blog Management System** built using **Django**, featuring user authentication, category & post management, and a custom admin-style dashboard.

This project demonstrates real-world backend development concepts including CRUD operations, authentication, relational database modeling, and clean UI integration with Django templates.

---

## 🚀 Features

### 👤 Authentication
- User registration & login
- Logout functionality
- Protected dashboard routes using `login_required`

### 📂 Category Management (Dashboard)
- Add new categories
- Edit existing categories
- Delete categories
- Prevent duplicate category names
- Display categories in a clean, responsive table

### 📝 Blog Post Management (Dashboard)
- Add new blog posts
- Edit blog posts
- Delete blog posts
- Assign category & author
- Upload blog images
- Draft / Published status
- Featured post support

### 🌐 Frontend Blog
- View blogs by category
- Search blogs
- Individual blog detail pages
- Featured posts highlighting

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, Bootstrap 5
- **Database:** SQLite
- **Authentication:** Django Auth
- **Forms:** Django Crispy Forms
- **Media Handling:** Django Media Files

---

## 📁 Project Structure

Blog_Website/
│
├── blog_main/ # Main project settings
├── blogs/ # Blog & Category app
├── dashboard/ # Dashboard (Admin-like panel)
├── templates/
│ ├── base/
│ ├── dashboard/
│ └── blogs/
├── static/ # CSS, JS
├── media/ # Uploaded images
├── db.sqlite3
└── manage.py


---

## 🧩 Database Models

### Category
- `category_name`
- `created_at`
- `updated_at`

### Blog
- `title`
- `slug`
- `category`
- `author`
- `blog_image`
- `short_description`
- `blog_body`
- `status` (draft / published)
- `is_feacherd`
- `created_at`
- `updated_at`

---

## ▶️ How to Run the Project


### 1.Clone the repository

git clone https://github.com/your-username/django-blog.git


### 2.Create & activate virtual environment

python -m venv env
source env/bin/activate   # Windows: env\Scripts\activate


### 3.Install dependencies

pip install -r requirements.txt


### 4.Apply migrations

python manage.py migrate


### 5.Create superuser

python manage.py createsuperuser


### 6.Run the server

python manage.py runserver


### 7.Open in browser

http://127.0.0.1:8000/

### 8. Dashboard Access
http://127.0.0.1:8000/dashboard/


(Login required)

## 🎯 What This Project Demonstrates
Django MVT architecture

CRUD operations

Authentication & authorization

Relational database design

Media file handling

Clean, reusable templates

Dashboard-style UI without Django Admin

### 🔮 Future Enhancements (Optional)
Comments system

Role-based access (Admin / Editor)

Pagination

REST API (Django REST Framework)

Deployment (Render / Railway)

## 👨‍💻 Author
Astitva Mishra
