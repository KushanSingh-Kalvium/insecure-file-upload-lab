# Insecure File Upload — Learning Lab

**Concept:** Insecure File Upload → demonstration of how allowing unrestricted file uploads can expose a web server to attacker-controlled files.

**Level:** Beginner  
**Format:** Docker + docker-compose (3 containers)

---

## Why this matters
File upload functionality is common (profile pictures, document uploads). If an application accepts files without validating type, extension, or content and exposes uploads publicly, an attacker can deposit malicious files (web shells, scripts, payloads) which can enable defacement, data leakage, or remote code execution in real environments.

This lab is intentionally **safe**: uploaded files are stored and served by a Python/Flask app (Flask will not execute PHP or Windows binaries), so learners can practice safely.

---

## What’s included
- `docker-compose.yml` — orchestrates three containers
- `vulnerable-app/` — Flask app that accepts and serves uploads
  - `app.py`, `Dockerfile`, `requirements.txt`, `uploads/`
- `safe-server/` — simple logger that receives upload notifications
  - `logger.py`, `Dockerfile`, `requirements.txt`
- `attacker/` — attacker box (bash + tools) with `rev.py` demo script
  - `rev.py`, `Dockerfile`
- Example payloads:
  - `fake-shell.php`, `shell.php.txt`, `reverse_shell.py` (all harmless/fake)
- `.gitignore`

---

## Architecture (high level)
Mermaid diagram (rendered on GitHub or use the ASCII fallback below):

```mermaid
flowchart LR
  Attacker[Attacker Box<br/>(attacker-box)] -->|HTTP POST file| Vulnerable[Vulnerable App<br/>(vuln-app:5000)]
  Vulnerable -->|POST JSON log| Safe[Safe Server<br/>(safe-server:9000)]
  Vulnerable -->|serve files| Browser[Browser/Analyst]
