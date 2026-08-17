# ShopEase - Modern E-Commerce Web Store

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**ShopEase** is a full-featured, production-quality E-Commerce storefront built with Python, Django, SQLite, Vanilla HTML5, CSS3, and JavaScript. Designed with commercial aesthetics, clean typography, responsive design, and session-based cart operations, ShopEase provides a realistic online shopping experience.

---

## 🌟 Key Features

- **Storefront & Catalog**: Modern hero showcase, announcement banner, featured products, and responsive product cards with price discounts and star ratings.
- **Dynamic Search & Filtering**: Instant search query filtering, category tabs (Electronics, Audio, Footwear, Accessories), and multi-criteria sorting (Price, Rating, Newest, Name).
- **Rich Product Detail View**: High-resolution image previews, real-time stock availability badges, customer review metrics, quantity selector, and related products recommendations.
- **Session-Based Cart**: Dynamic cart management powered by Django sessions. Add, update, and remove items with instant AJAX calculations and non-intrusive toast notifications.
- **Seamless Checkout & Order Processing**: Full customer delivery details form with client-side & server-side validation, itemized order summary, automatic order ID generation (`ORD-XXXXX`), database persistence, and cart cleanup.
- **Order Confirmation**: Clean success page summarizing order details, customer contact info, delivery address, item breakdown, and total paid.
- **Django Admin Management**: Custom `/admin/` portal configured for Product catalog management, Order tracking with inline item inspection, and status updates.
- **100% Mobile Responsive**: Customized flexbox & grid system with mobile drawer menu; smooth layout adaptation across Desktop, Laptop, Tablet, and Mobile viewports.

---

## 🛠️ Tech Stack

### Frontend
- **HTML5**: Semantic tags, accessible forms, meta descriptions.
- **CSS3**: Custom design tokens, CSS Grid, Flexbox, responsive media queries (No Tailwind/React dependencies).
- **Vanilla JavaScript**: Mobile drawer toggle, AJAX fetch request handlers, cart badge counters, form validation, and toast notification popups.

### Backend
- **Python**: 3.10+
- **Django**: 5.2 (Models, Views, URLs, Context Processors, Sessions, Messages, Admin)
- **SQLite3**: Lightweight relational database storing products, orders, and order items.

---

## 📁 File Structure

```
ecommerce-store/
├── ecommerce/                # Core Django Project Configuration
│   ├── settings.py           # Project settings & app registration
│   ├── urls.py               # Root URL router
│   ├── wsgi.py               # WSGI server entry point
│   └── ...
├── store/                    # E-Commerce App Application
│   ├── admin.py              # Customized Django Admin interfaces
│   ├── cart.py               # Session-based Cart manager class
│   ├── context_processors.py # Global Cart badge & total processor
│   ├── models.py             # Product, Order, OrderItem DB models
│   ├── urls.py               # App routes & endpoints
│   └── views.py              # Storefront, Detail, Cart, Checkout, Success views
├── templates/
│   └── store/                # HTML Templates
│       ├── base.html         # Master layout with Navbar & Footer
│       ├── home.html         # Homepage & Product Grid
│       ├── product_detail.html # Product details view
│       ├── cart.html         # Shopping Cart page
│       ├── checkout.html     # Shipping form & summary
│       └── success.html      # Order confirmation summary
├── static/
│   ├── css/
│   │   └── style.css         # Modern commercial stylesheet & design system
│   ├── js/
│   │   └── script.js         # Vanilla JS interactivity & AJAX cart handlers
│   └── images/
│       └── products/         # High quality SVG/WebP product photography assets
├── seed_data.py              # Database seeding script for sample products
├── manage.py                 # Django management CLI
├── requirements.txt          # Python dependencies
└── README.md                 # Documentation
```

---

## 🚀 Installation & Setup Guide

Follow these simple steps to run ShopEase locally on your machine:

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/ecommerce-store.git
cd ecommerce-store
```

### 2. Create and Activate Virtual Environment (Optional but Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Seed Sample Product Data
```bash
python seed_data.py
```

### 6. Create Superuser for Admin Panel (Optional)
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Open your browser and navigate to **`http://127.0.0.1:8000/`** to explore ShopEase!
Access the Admin Dashboard at **`http://127.0.0.1:8000/admin/`**.

---

## 📸 Screenshots

*(Add screenshots of your project here before showcasing on LinkedIn or GitHub)*

- **Homepage & Catalog Grid**: `docs/screenshots/home.png`
- **Product Detail Page**: `docs/screenshots/detail.png`
- **Shopping Cart**: `docs/screenshots/cart.png`
- **Checkout Form & Summary**: `docs/screenshots/checkout.png`
- **Order Success Page**: `docs/screenshots/success.png`

---

## 🔮 Future Improvements

- [ ] User account registration & login system with order history dashboard.
- [ ] Integration with payment gateways (Stripe / PayPal / Razorpay API).
- [ ] Customer product rating & review submission form.
- [ ] Wishlist functionality.

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.
