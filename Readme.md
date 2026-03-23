# 🛒 Django E-commerce Website

A fully functional **E-commerce web application** built using **Django**. This project includes product listing, cart management, user authentication, order placement, and Razorpay payment integration.

---

## 🔗 GitHub Repository

👉 https://github.com/amin20033/shopping.git

---

## 🚀 Features

- 🔐 User Authentication (Login, Register, Logout)
- 🛍️ Product Listing (Mobile, Laptop, Top Wear, Bottom Wear)
- 🛒 Add to Cart / Remove / Update Quantity
- 📦 Order Placement System
- 💳 Razorpay Payment Integration
- 📍 User Address Management
- 📄 Order History Tracking
- ❌ Empty Cart Handling
- 📊 Dynamic Pricing Calculation

---

## 🧑‍💻 Tech Stack

- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python, Django  
- **Database:** SQLite3 (default Django DB)  
- **Payment Gateway:** Razorpay  

---

## 📂 Project Structure

```
ecommerce-project/
│── app/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── templates/
│   ├── static/
│
│── manage.py
│── db.sqlite3
│── requirements.txt
```

---

## 🧱 Database Models

### 👤 Customer
- Stores user address details  
- Linked with Django User model  

### 📦 Product
- Title, pricing, description, brand, category, image  

### 🛒 Cart
- Stores user cart items with quantity  

### 💳 Payment
- Razorpay order & payment details  
- Tracks payment status  

### 📦 OrderPlaced
- Stores completed orders  
- Tracks status (Accepted, Packed, Delivered, etc.)

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/amin20033/shopping.git
cd shopping
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

### 6️⃣ Run Server

```bash
python manage.py runserver
```

---

## 💳 Payment Flow

1. User clicks checkout  
2. Razorpay order is created  
3. Payment is completed  
4. Backend verifies payment  
5. Order is placed and cart is cleared  

---

## 🔄 Key Functionalities

- Cart management (Add, Remove, Update)  
- Dynamic price calculation with shipping  
- Secure payment verification  
- Order tracking system  

---

## 🙌 Author

**Sk Aminur Rahman**

---

## ⭐ Conclusion

This project demonstrates:
- Django fundamentals  
- CRUD operations  
- Payment gateway integration  
- Real-world E-commerce workflow  