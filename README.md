# 🧬 AI Drug Discovery Assistant 🔬

## 📌 1. Project Description

The **AI Drug Discovery Assistant** is a full-stack web application that predicts molecular properties, evaluates drug-likeness, and generates optimized candidate molecules from **SMILES string inputs**.

It integrates AI reasoning via the Cerebras cloud to provide scientific explanations and suggestions, while storing results in a MySQL database for historical tracking.

This system demonstrates how AI can accelerate early-stage drug discovery by combining cheminformatics concepts with modern web technologies.

---

## ✨ 2. Key Features

- 🔎 **Molecule Analysis**
  - Predicts binding affinity
  - Drug-likeness score
  - Toxicity risk
  - Solubility estimate

- 🤖 **AI-Generated Explanations**
  - Natural-language reasoning for pharmacological properties

- 🧪 **Candidate Molecule Generation**
  - Suggests improved derivative SMILES strings
  - Predicts improvement scores

- 🗃️ **Database History**
  - Stores molecules and predictions in MySQL via SQLAlchemy ORM

- 🛟 **Intelligent Fallback Mode**
  - Uses simulated responses if the AI API is unavailable

---

## 📁 3. Folder Structure

```
ai-drug-discovery/
│
├── database/
│   ├── schema.sql
│   └── sample_data.sql
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── models.py
│   ├── ai_service.py
│   ├── requirements.txt
│   ├── .env.example
│   └── ...
│
└── frontend/
    ├── index.html
    ├── styles.css
    └── app.js
```

---

## 🧰 4. Requirements

**Operating System**
- Windows 10 or Windows 11

**Software**
- Python 3.9 or higher
- MySQL Server or MariaDB
- PowerShell or VS Code Terminal
- Web browser (Chrome recommended)

**Optional**
- VS Code Live Server extension

---

## ⚙️ 5. Installation & Setup (Windows)

> ⚠️ All commands below are designed for **PowerShell or VS Code terminal**

---

### 🗄️ A. Database Setup

1. Ensure MySQL Server is running.

2. Open PowerShell and navigate to the project root:

```powershell
cd path\to\ai-drug-discovery
```

3. Create the database and tables:

```powershell
Get-Content database\schema.sql | mysql -u root -p
```

4. (Optional) Load sample data:

```powershell
Get-Content database\sample_data.sql | mysql -u root -p
```

Enter your MySQL password when prompted.

---

### 🔐 B. Environment Configuration

Navigate to backend:

```powershell
cd backend
```

Rename environment file:

```powershell
Rename-Item .env.example .env
```

Edit `.env` and configure:

```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DB=drug_discovery_db
CEREBRAS_API_KEY=your_api_key_here
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
```

Leave API key blank to use simulation fallback mode.

---

### 🐍 C. Backend Setup & Execution

Make sure you are inside the `backend` folder.

#### 1️⃣ Create Virtual Environment

```powershell
python -m venv venv
```

#### 2️⃣ Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If execution is blocked:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate again.

#### 3️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

#### 4️⃣ Start Flask Server

```powershell
python app.py
```

Server will start at:

```
http://127.0.0.1:5000
```

---

### 🌐 D. Frontend Execution

Open a new PowerShell or VS Code terminal.

Navigate to frontend:

```powershell
cd path\to\ai-drug-discovery\frontend
```

Open the application:

```powershell
Start-Process index.html
```

Or simply double-click `index.html`.

---

## 🧪 6. Example Input & Output

### Input

Name: Aspirin

SMILES:

```
CC(=O)OC1=CC=CC=C1C(=O)O
```

### Example Output

- Binding Affinity: −7.2 kcal/mol  
- Drug-Likeness: 0.85  
- Toxicity: Low  
- Solubility: Moderate  

Explanation:
Identifies the compound as a typical NSAID with favorable pharmacokinetic properties.

Generated Candidate:

```
CC(=O)OC1=CC=CC=C1C(=O)NC
```

---

## 🔌 7. API Endpoints

### POST /api/analyze

Request Body:

```json
{
  "smiles": "CC(=O)OC1=CC=CC=C1C(=O)O",
  "name": "Aspirin"
}
```

Response:
Returns predictions, explanation, and generated candidates.

---

### GET /api/history

Returns the 20 most recent molecule analyses.

---

## 🛠️ 8. Troubleshooting (Windows)

### PowerShell Script Execution Blocked

Run:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### MySQL Command Not Found

Add MySQL `bin` directory to Windows PATH:

```
C:\Program Files\MySQL\MySQL Server 8.0\bin
```

Restart terminal after updating PATH.

### CORS Errors

- Ensure Flask-CORS is installed
- Backend server is running
- API URL in `app.js` is correct

### Database Connection Errors

- Verify MySQL server is running
- Check `.env` credentials
- Ensure database `drug_discovery_db` exists

---

## 🎯 Educational Purpose

This project demonstrates:

- AI-assisted drug discovery concepts  
- REST API development  
- Flask backend architecture  
- MySQL database integration  
- Environment configuration using `.env`  
- Cloud AI service integration  

---

## 📜 License

This project is intended for academic and educational use.