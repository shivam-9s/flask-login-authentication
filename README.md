# 🔐 Flask Login Authentication System

A simple and clean **Login Authentication Web Application** built using **Flask (Python)**, **HTML**, and **CSS**.  
This project demonstrates a basic user authentication flow including **login, dashboard access, and logout functionality**.

The application verifies user credentials and redirects authenticated users to a protected dashboard page.

---

# 📸 Project Preview

## Login Page
<img width="1927" height="1027" alt="image" src="https://github.com/user-attachments/assets/b820d084-1cc9-4d16-b6e5-7b9c8f522a9a" />


## Dashboard
<img width="1927" height="1027" alt="image" src="https://github.com/user-attachments/assets/e5733c47-6719-459f-afe0-c6343c23a106" />


---

# 🚀 Features

- User Login System
- Dashboard after successful login
- Logout functionality
- Clean and modern UI
- Flask routing
- Template rendering with Jinja2
- Static CSS styling
- Gradient background UI

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|--------|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Page structure |
| CSS | Styling |
| Jinja2 | Template rendering |

---

# 📂 Project Structure

```
Login_Project
│
├── app.py
│
├── templates
│   ├── login.html
│   └── dashboard.html
│
├── static
│   └── style.css
│
├── images
│   ├── login.png
│   └── dashboard.png
│
├── venv
│
└── README.md
```

---

# ⚙️ Installation and Setup

### 1️⃣ Clone the Repository

```
git clone https://github.com/shivam-9s/flask-login-system.git
```

---

### 2️⃣ Navigate to the Project Folder

```
cd flask-login-system
```

---

### 3️⃣ Create Virtual Environment

```
python -m venv venv
```

---

### 4️⃣ Activate Virtual Environment

Windows

```
venv\Scripts\activate
```

Mac / Linux

```
source venv/bin/activate
```

---

### 5️⃣ Install Flask

```
pip install flask
```

---

### 6️⃣ Run the Application

```
python app.py
```

---

### 7️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

# 🔑 Demo Login Credentials

```
Username: shivam
Password: 1234
```

---

# 🔄 Application Flow

1️⃣ User opens the login page  

2️⃣ User enters username and password  

3️⃣ Flask backend validates the credentials  

4️⃣ If valid → redirect to dashboard  

5️⃣ If invalid → show error message  

6️⃣ User can logout and return to login page

---

# 📄 app.py Overview

The Flask backend handles:

- Routing
- Login authentication
- Dashboard access
- Logout functionality

Example logic:

```
if username == "shivam" and password == "1234":
    return redirect("/dashboard")
else:
    return "Invalid username or password"
```

---

# 🎯 Learning Outcomes

Through this project, the following concepts were implemented:

- Flask web application structure
- Template rendering using Jinja2
- Handling HTTP GET and POST requests
- Static file management in Flask
- Basic authentication logic
- Frontend and backend integration

---

# 🚀 Future Improvements

Some features that can enhance this project:

- User registration system
- Database integration (SQLite / MongoDB)
- Password hashing
- Session management
- Role-based authentication
- Responsive UI with Bootstrap or Tailwind
- Deployment on cloud platforms (Render / Heroku / AWS)

---

# 👨‍💻 Author

**Shivam**

Data Science | AI | Machine Learning | Web Development

GitHub:  
https://github.com/shivam-9s

---

# ⭐ If you like this project

Give it a ⭐ on GitHub!
