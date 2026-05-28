# 🛒 E-Commerce Website

A full-featured e-commerce web application built with **Django** and **SQLite**. It includes product listings, categories, vendor management, cart/order handling, product reviews, wishlists, user authentication, and a rich admin dashboard powered by **Jazzmin**.

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.x (Python) |
| Database | SQLite3 |
| Frontend | HTML, CSS, JavaScript |
| Admin UI | Jazzmin |
| Auth | Custom User Model (`userauths`) |

---

## 📁 Project Structure

```
ecomrj/
├── core/                   # Main app — products, categories, vendors, orders
│   ├── models.py           # Category, Vendor, Product, Cart, Review, Wishlist
│   ├── views.py            # Core views
│   ├── urls.py             # Core URL routes
│   ├── admin.py            # Admin panel config
│   └── context_processor.py
├── userauths/              # Custom user authentication app
│   ├── models.py           # Custom User model
│   ├── views.py            # Login, Register, Logout
│   └── forms.py
├── templates/              # HTML templates
│   ├── core/               # Product, category, index pages
│   ├── userauths/          # Login & registration pages
│   └── partials/           # Base layout, navbar, footer
├── static/                 # CSS, JS, images, icons
├── media/                  # User-uploaded files
├── ecomrj/                 # Project config (settings, urls, wsgi)
├── manage.py
└── db.sqlite3              # SQLite database
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/Unnati1007/E-commerce-website.git
cd E-commerce-website
```

### 2. Create & Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django pillow jazzmin shortuuid
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Admin Access)

```bash
python manage.py createsuperuser
```

> Enter a username, email, and password when prompted
> username: unnati_17 email: unnatijadon1007@gmail.com password: jadon@123

### 6. Run the Development Server

```bash
python manage.py runserver
```

---

## 🌐 Access the App

| URL | Description |
|-----|-------------|
| `http://127.0.0.1:8000/` | Main storefront |
| `http://127.0.0.1:8000/admin/` | Admin dashboard (Jazzmin) |
| `http://127.0.0.1:8000/sign-up/` | User registration |
| `http://127.0.0.1:8000/sign-in/` | User login |

---

## ✨ Features

- 🏠 **Homepage** — Banners, featured products, categories, blogs, testimonials
- 📦 **Products** — Listing, detail pages, image gallery, discount percentage
- 🗂️ **Categories** — Browse products by category
- 🏪 **Vendors** — Multi-vendor support with ratings
- 🛒 **Cart & Orders** — Add to cart, place orders, track order status
- ⭐ **Reviews & Ratings** — 1–5 star product reviews
- ❤️ **Wishlists** — Save favourite products
- 👤 **User Auth** — Register, login, logout with custom user model
- 🛠️ **Admin Panel** — Full CRUD via Jazzmin-powered Django admin

---

## 🖼️ Admin Dashboard

The admin panel uses [Jazzmin](https://django-jazzmin.readthedocs.io/) for a modern UI.

- **Site Header:** Unnati
- **Brand:** You order, we deliver
- Access at: `http://127.0.0.1:8000/admin/`

---

## 📸 Static Assets

Static files are located in `/static/assets/` and include:
- Product images (jewellery, shoes, jackets, watches, etc.)
- Category icons (SVG)
- Blog images, banners, testimonials
- Custom CSS (`style.css`) and JS (`script.js`)

---

## 🗄️ Database Models

| Model | Description |
|-------|-------------|
| `Category` | Product categories with images |
| `Vendor` | Sellers with contact & rating info |
| `Product` | Items with price, SKU, status, stock |
| `ProductImages` | Multiple images per product |
| `CartOrder` | Customer orders with payment status |
| `CartOrderItems` | Individual items within an order |
| `ProductReview` | Star ratings + text reviews |
| `wishlists` | User's saved products |
| `Address` | Saved delivery addresses |

---

## 🔒 Environment & Security

- `DEBUG = True` — for development only
- `SECRET_KEY` — change before deploying to production
- `ALLOWED_HOSTS = []` — add your domain for production

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👩‍💻 Author

**Unnati** — [GitHub](https://github.com/Unnati1007)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
