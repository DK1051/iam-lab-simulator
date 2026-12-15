![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Active-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

# Identity & Access Management (IAM) Lab Simulator v1.4

A security-focused Python application simulating a professional IAM environment. This project demonstrates the implementation of the **Joiner-Mover-Leaver (JML)** identity lifecycle, secure authentication, and database-driven access control.

## 🚀 Key Technical Features

### 1. Identity Lifecycle Management (JML)
The simulator handles the core phases of a user's lifecycle within an organization:
* **Joiner:** Automated provisioning via SQLite database migration.
* **Mover:** Admin menu option to move a user to another department (IAM, HR, Finance, IT). The department is stored in its own column and the user's role is unchanged. The move writes audit log entries that *simulate* revoking the old department's permissions and granting the new one; the lab has no real per-department permissions to revoke.
* **Leaver:** Instant account deactivation logic that prevents "ghost accounts" from remaining active in the system.

### 2. Defensive Security Controls
* **Password Hashing:** Implements `bcrypt` with salt to protect credentials against rainbow table attacks.
* **SQL Injection Prevention:** All database interactions use **parameterized queries** (`?` placeholders) to prevent SQLi.
* **Input Sanitization (The Shield):** A Regex-based validation layer that blocks malicious or malformed usernames before they reach the authentication logic.
* **Adaptive Lockout Policy:** Automatically locks accounts after 5 failed login attempts to mitigate brute-force attacks.

### 3. Authorization & Governance
* **RBAC (Role-Based Access Control):** Uses a hierarchical permission model defined in `roles.json`.
* **Role Inheritance:** Each role inherits the permissions of the role below it (guest → analyst → admin).
* **Audit Logging:** Login attempts and administrative changes are timestamped and recorded in `audit.log`. Access decisions (granted or denied) are recorded in `access.log`.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Database:** SQLite3 (Stateful persistence)
* **Security Libraries:** Bcrypt (Hashing), Re (Regex validation)
* **Deployment:** Docker (Containerized environment)

## 📦 Installation & Setup

1. **Clone the repository:**
```bash
   git clone https://github.com/DK1051/iam-lab-simulator.git
   cd iam-lab-simulator
```

2. **Create and activate a virtual environment:**
```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
   pip install -r requirements.txt
```

4. **Set up the database:**
```bash
   python migrate.py
```

5. **Run the application:**
```bash
   python main.py
```

## 🐳 Running with Docker
```bash
   docker build -t iam-lab .
   docker run -it iam-lab
```

## 📊 SOC Dashboard
```bash
   export DASHBOARD_PASSWORD='choose-your-own'
   streamlit run dashboard.py
```
   Access the dashboard at `http://localhost:8501`. The password is read from the `DASHBOARD_PASSWORD` environment variable; the dashboard stays locked if it is not set.

## 🔐 Threat Model
See [THREAT_MODEL.md](THREAT_MODEL.md) for a full breakdown of attacks defended against, known limitations, and production scaling considerations.

## 👤 Author
**Eojin Kim** — *Focus: Identity & Access Management (IAM) and Security Operations.*


