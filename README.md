# Insecure File Upload — Docker-Based Cybersecurity Learning Lab

A beginner-friendly, safe, containerized cybersecurity lab demonstrating the **Insecure File Upload** vulnerability.  
This environment consists of **three Docker containers**:

- A **vulnerable Flask web app** that accepts any file upload (including malicious files).
- A **safe logging server** that records upload events.
- An **attacker box** where learners can simulate actual attacks.

This lab is designed for students who want hands-on experience with web security vulnerabilities in a fully safe environment.

## ⭐ Why This Concept Matters

Many applications allow users to upload files (profile photos, PDFs, resumes, etc.).  
If file uploads are not properly validated, attackers can upload:

- Malicious scripts  
- Fake files with wrong extensions  
- Web shells  
- Malware  
- Phishing pages  

This can lead to:

- Unauthorized code execution  
- Website defacement  
- Data breaches  
- Malware distribution  
- Complete server takeover  

This lab **simulates the attack safely**: the app stores malicious files but does **not** execute them (Flask cannot execute PHP).

## 🏗 Architecture Diagram

### Mermaid Diagram (GitHub-Compatible)

```mermaid
flowchart LR
    AttackerBox["Attacker Box (attacker-box)"] -->|Uploads file| VulnerableApp["Vulnerable App (vuln-app:5000)"]
    VulnerableApp -->|POST JSON log| SafeServer["Safe Server (safe-server:9000)"]
    Browser["Browser / Student"] -->|GET /uploads/*| VulnerableApp
```

### ASCII Fallback

```
[Attacker Box] --POST file--> [Vulnerable App]
[Vulnerable App] --POST log--> [Safe Server]
[Browser/Student] <--GET /uploads/*-- [Vulnerable App]
```

## 📦 Repository Structure

```
/
├── docker-compose.yml
├── README.md
├── attacker/
│   ├── Dockerfile
│   └── rev.py
├── safe-server/
│   ├── Dockerfile
│   ├── logger.py
│   └── requirements.txt
├── vulnerable-app/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   └── uploads/   (empty folder)
└── fake-malicious-files/
    ├── fake-shell.php
    ├── shell.php.txt
    └── reverse_shell.py
```

## 🚀 Getting Started

### 1️⃣ Build & Start the Lab
Run this in the project root:

```bash
docker-compose up --build
```

This launches 3 containers:

| Container     | Description                  | Port |
|---------------|------------------------------|------|
| vuln-app      | Vulnerable web app (Flask)   | 5000 |
| safe-server   | Logging server (Flask)       | 9000 |
| attacker-box  | Attacker environment         | N/A  |

## 🌐 Access Points

### Vulnerable Web App  
```
http://localhost:5000
```

### Safe Logging Server  
(Not a webpage; accepts POST only)

View logs via:

```bash
docker logs safe-server
```

## 🧪 Step-by-Step Attack Demonstration

### ✔ Step 1 — Open the vulnerable app
Visit:

```
http://localhost:5000
```

### ✔ Step 2 — Upload a benign file
Upload an image like:
```
test.jpg
```

### ✔ Step 3 — Upload a fake malicious file
Use one of the included:
- fake-shell.php
- shell.php.txt

### ✔ Step 4 — Confirm file stored:

```bash
docker exec -it vuln-app ls /app/uploads
```

### ✔ Step 5 — Access uploaded file:

```
http://localhost:5000/uploads/fake-shell.php
```

It will show or download the text — NOT execute.

### ✔ Step 6 — Check safe logs:

```bash
docker logs safe-server
```

### ✔ Step 7 — Attack from attacker-box:

```bash
docker exec -it attacker-box bash
curl -X POST -F "file=@fake-shell.php" http://vuln-app:5000/upload
```

## 🔧 How This Lab Is Safe

- Uploaded PHP/EXE/JS files cannot execute  
- Containers isolate risk  
- Fake malicious files are harmless  
- Logging server only receives JSON  

## 🛠 How to Fix the Vulnerability

- Strict MIME validation  
- Allowlist file extensions  
- Inspect magic bytes  
- Store uploads outside web root  
- Use random filenames  
- Apply size limits  

## 📚 Learning Objectives

Students will learn:

- How insecure upload flaws work  
- Why validation is critical  
- How attackers exploit uploads  
- How logging aids detection  

## 📝 Evaluation Checklist

✔ docker-compose.yml  
✔ Dockerfiles  
✔ Vulnerable Flask app  
✔ Safe logging server  
✔ Attacker environment  
✔ Fake malicious files  
✔ Full README  
✔ Diagram  
✔ Step-by-step instructions  

