# Yuvraj — Developer Portfolio Website (Python Flask)

Modern, responsive developer portfolio built with **Python Flask**, **HTML5**, **CSS3**, **JavaScript**, **Jinja2**, and **SQLite** for contact form persistence.

## Project Structure

```text
portfolio/
  app.py
  config.py
  portfolio_data.py
  requirements.txt
  .env.example
  README.md
  templates/
    base.html
    index.html
    404.html
  static/
    css/
      style.css
    js/
      script.js
    images/
      profile.svg
      project-1.svg
      project-2.svg
      project-3.svg
      cert-1.svg
      cert-2.svg
    files/
      resume.pdf
```

## Quick Customization Guide

1. **Edit Personal Details, Skills, Projects, Education & Certificates:**
   Open `portfolio_data.py` and replace all fields marked `[Sample Placeholder]`.
2. **Replace Profile & Project Images:**
   Put your images in `static/images/` and update the filenames in `portfolio_data.py`.
3. **Replace Resume PDF:**
   Overwrite `static/files/resume.pdf` with your actual PDF resume (or update `RESUME_FILENAME` in `.env`).
4. **Add Experience Later:**
   Add items to `EXPERIENCE` in `portfolio_data.py` whenever you complete an internship or freelance project. When `EXPERIENCE` is empty, the site displays a dedicated Fresher highlight section.

## Local Installation & Run Instructions

```bash
cd portfolio
python -m venv venv
```

Activate the virtual environment:
- **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
- **Windows (CMD):** `venv\Scripts\activate.bat`
- **macOS / Linux:** `source venv/bin/activate`

Install dependencies and configure environment:

```bash
pip install -r requirements.txt
copy .env.example .env   # On macOS/Linux: cp .env.example .env
python app.py
```

Open `http://127.0.0.1:5000` in your browser.
