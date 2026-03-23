<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Django E-commerce Project</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            line-height: 1.6;
            background-color: #f9f9f9;
        }
        h1, h2 {
            color: #333;
        }
        .container {
            background: #fff;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        code {
            background: #eee;
            padding: 5px;
            border-radius: 5px;
        }
        ul {
            margin-left: 20px;
        }
        .section {
            margin-bottom: 25px;
        }
    </style>
</head>
<body>

<div class="container">

    <h1>🛒 Django E-commerce Website</h1>

    <p>
        A fully functional <strong>E-commerce web application</strong> built using <strong>Django</strong>.
        This project includes product listing, cart management, user authentication,
        order placement, and Razorpay payment integration.
    </p>

    <div class="section">
        <h2>🚀 Features</h2>
        <ul>
            <li>User Authentication (Login, Register, Logout, Password Reset, Password Change)</li>
            <li>Product Listing (Mobile, Laptop, Top Wear, Bottom Wear)</li>
            <li>Add to Cart / Remove / Update Quantity</li>
            <li>Order Placement System</li>
            <li>Razorpay Payment Integration</li>
            <li>User Address Management</li>
            <li>Order History Tracking</li>
            <li>Empty Cart Handling</li>
            <li>Dynamic Pricing Calculation</li>
        </ul>
    </div>

    <div class="section">
        <h2>🧑‍💻 Tech Stack</h2>
        <ul>
            <li><strong>Frontend:</strong> HTML, CSS, JavaScript</li>
            <li><strong>Backend:</strong> Python, Django</li>
            <li><strong>Database:</strong> SQLite3</li>
            <li><strong>Payment Gateway:</strong> Razorpay</li>
        </ul>
    </div>

    <div class="section">
        <h2>📂 Project Structure</h2>
        <pre>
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
        </pre>
    </div>

    <div class="section">
        <h2>🧱 Database Models</h2>
        <ul>
            <li><strong>Customer:</strong> Stores user address details</li>
            <li><strong>Product:</strong> Contains product details like price, category, image</li>
            <li><strong>Cart:</strong> Stores user cart items with quantity</li>
            <li><strong>Payment:</strong> Handles Razorpay transactions</li>
            <li><strong>OrderPlaced:</strong> Stores completed orders</li>
        </ul>
    </div>

    <div class="section">
        <h2>⚙️ Installation & Setup</h2>

        <h3>1. Clone Repository</h3>
        <code>git clone https://github.com/amin20033/shopping.git</code>

        <h3>2. Create Virtual Environment</h3>
        <code>python -m venv venv</code>

        <h3>3. Install Dependencies</h3>
        <code>pip install -r requirements.txt</code>

        <h3>4. Run Migrations</h3>
        <code>python manage.py makemigrations</code><br>
        <code>python manage.py migrate</code>

        <h3>5. Create Superuser</h3>
        <code>python manage.py createsuperuser</code>

        <h3>6. Run Server</h3>
        <code>python manage.py runserver</code>
    </div>

    <div class="section">
        <h2>💳 Payment Flow</h2>
        <ol>
            <li>User clicks checkout</li>
            <li>Razorpay order is created</li>
            <li>Payment is completed</li>
            <li>Backend verifies payment</li>
            <li>Order is placed and cart is cleared</li>
        </ol>
    </div>

    <div class="section">
        <h2>🔄 Key Functionalities</h2>
        <ul>
            <li>Cart management (Add, Remove, Update)</li>
            <li>Dynamic price calculation with shipping</li>
            <li>Secure payment verification</li>
            <li>Order tracking system</li>
        </ul>
    </div>

    <div class="section">
        <h2>🙌 Author</h2>
        <p><strong>Sk Aminur Rahman</strong></p>
    </div>

    <div class="section">
        <h2>⭐ Conclusion</h2>
        <p>
            This project demonstrates Django fundamentals, CRUD operations,
            payment gateway integration, and a real-world E-commerce workflow.
        </p>
    </div>

</div>

</body>
</html>