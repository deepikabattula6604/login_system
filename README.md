# Login System

A simple web-based Login and Registration System developed using
Python, Flask, HTML, and CSS. The application provides pages for
home, user registration, login, and displaying operation results.

# Project Overview

This project demonstrates the basic implementation of a web
authentication workflow using the Flask framework. User registration
details are stored in a local users.txt file, and Flask routes are
used to connect the frontend pages with the backend logic.

# Features

Home page

User registration

Login functionality

Form data handling with Flask

Local user-data storage using users.txt

Result/success message page

HTML templates with CSS styling

Simple project structure suitable for learning Flask fundamentals

# Technologies Used

Python 3

Flask

HTML5

CSS3

Visual Studio Code

Project Structure
``` text
login_system/
│
├── app.py
├── users.txt
│
├── static/
│   └── style.css
|
│__screenshorts/
|   |___output
|   |___output1
|   |___output2
|   
└── templates/
    ├── home.html
    ├── login.html
    ├── register.html
    └── result.html
```
# How It Works

The Flask application starts from app.py.

The / route displays home.html.

The /register route accepts GET and POST requests.

During registration, the submitted username and password are written
to users.txt.

The application displays a registration-success result page.

The /login route receives login details and checks the stored user
information.

HTML pages are rendered through Flask's render_template()
function.

CSS styling is loaded from the static folder.

# Installation

Open the project folder in VS Code and install Flask:

pip install flask

# Run the Application

From the project directory, run:

python app.py

Then open the local Flask address shown in the terminal, commonly:

http://127.0.0.1:5000/

Important Note

This is an educational project. The current implementation stores
passwords in a plain text file (users.txt). For a real-world
authentication system, passwords should never be stored as plain text. A
database and secure password hashing such as Werkzeug's password-hashing
functions should be used.

## 📸 Project Output

### Output 1

![ Login System Output](output.jpeg)

### Output 2

![ Login System Output](output1.png)

### Output 3

![ Login System Output](output2.png)

## 🌐 Live Demo

### 🚀 Live Application

[**View Live Demo**](https://your-login-system.onrender.com)

# Enhancements

Use SQLite/MySQL/PostgreSQL instead of users.txt

Hash passwords securely

Add Flask sessions and logout

Add form validation

Add duplicate username checking

Add password reset functionality

Improve error handling

Add responsive UI

Add CSRF protection

Deploy the application to a production hosting platform

# Author
Deepika Battula
