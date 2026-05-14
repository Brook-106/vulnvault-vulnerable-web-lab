# VulnVault - Vulnerable Web Application Lab

## Overview

VulnVault is an intentionally vulnerable web application created for cybersecurity learning, penetration testing practice, and educational demonstrations.

This project was built using:

* Python Flask
* SQLite
* HTML

The application contains common web vulnerabilities that can be tested safely in a local lab environment.

---

## Features

* Login system
* User dashboard
* Profile pages
* Search functionality
* SQLite backend

---

## Included Vulnerabilities

### SQL Injection (SQLi)

Authentication bypass through insecure SQL queries.

### Cross-Site Scripting (XSS)

Reflected XSS vulnerability in the search feature.

### Insecure Direct Object Reference (IDOR)

Unauthorized access to user profiles by modifying URL parameters.

---

## Technologies Used

* Python 3
* Flask
* SQLite
* HTML
* Kali Linux

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Brook-106/vulnvault-vulnerable-web-lab.git
cd vulnvault-vulnerable-web-lab
```

Create virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 app.py
```

Open in browser:

```txt
http://127.0.0.1:5000
```

---

## Test Credentials

### Normal Login

Username:

```txt
admin
```

Password:

```txt
admin123
```

---

## Vulnerability Demonstration

### SQL Injection

```txt
Username: ' OR 1=1--
Password: anything
```

---

### XSS

```txt
/search?q=<script>alert(1)</script>
```

---

### IDOR

```txt
/profile?id=1
/profile?id=2
```

---

## Educational Purpose Disclaimer

⚠️ This project is intentionally vulnerable.

This application was created strictly for:

* cybersecurity education
* local lab practice
* penetration testing demonstrations

Do NOT deploy this application on the public internet.

---

## Future Improvements

* File upload vulnerability
* Command injection lab
* Docker support
* Better UI
* Admin panel
* Secure version comparison

---

## Author

Adithyan M P

GitHub:
https://github.com/Brook-106
