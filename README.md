# Secure Login System

A Python-based secure login system that demonstrates **strong password policies, hashed password storage, and account lockout functionality**. This project is designed for learning and portfolio purposes in cybersecurity and Python programming.

---

## Features

- **User registration**
  - Enforces strong passwords (length, uppercase, lowercase, digits, special characters)
  - Prevents passwords containing the username
  - Hashes passwords using SHA-256

- **User login**
  - Verifies credentials securely
  - Tracks failed login attempts
  - Locks account for 15 minutes after 5 consecutive failed attempts

- **Persistent storage**
  - User data is stored in a JSON file (`users.json`)  
  - Failed attempts and lockouts persist across program restarts

- **Password masking**
  - Uses `stdiomask` to hide password input

---

## Installation

1. Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/secure-login-system.git
cd secure-login-system
```
2. Install dependencies:

pip install stdiomask



## Usage

Run the program:

python login_system.py


Follow the menu to register, login, or exit.


## Security Practices Demonstrated

Password hashing (SHA-256)

Password strength validation

Account lockout after multiple failed attempts

Prevention of passwords containing usernames

## Author

Ahmad Bussti
Cybersecurity Student, Euclea Business School, UAE
