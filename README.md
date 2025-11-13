# TenderBot & Portfolio

This repository contains two projects:

## 1. 🤖 TenderBot - Smart Chatbot for Tenders

An intelligent chatbot application built with Streamlit for handling tender-related inquiries.

### How to Run TenderBot:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the Streamlit app
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 2. 💼 Professional Portfolio Website

A modern, responsive portfolio website showcasing skills, projects, and achievements.

### How to Open Portfolio:

Simply open `portfolio.html` in your web browser:

```bash
# Option 1: Direct open
open portfolio.html

# Option 2: Using Python's HTTP server
python -m http.server 8000
# Then visit: http://localhost:8000/portfolio.html

# Option 3: Using Node.js http-server (if installed)
npx http-server
# Then visit: http://localhost:8080/portfolio.html
```

## 📁 Project Structure

```
.
├── app.py              # TenderBot Streamlit application
├── portfolio.html      # Portfolio website
├── style.css          # Portfolio styles
├── script.js          # Portfolio JavaScript
├── requirements.txt   # Python dependencies
├── auth.py           # Authentication utilities
├── utils.py          # Utility functions
└── README.md         # This file
```

## 🛠️ Technologies Used

### TenderBot:
- Python 3.9+
- Streamlit
- Pandas
- OpenPyXL

### Portfolio:
- HTML5
- CSS3
- JavaScript (Vanilla)
- Google Fonts (Cairo)

## 📝 Features

### TenderBot Features:
- Interactive chat interface
- Real-time processing simulation
- Clean and modern UI
- Easy to extend with AI capabilities

### Portfolio Features:
- Responsive design
- Smooth animations
- Interactive skill bars
- Project showcase
- Contact form
- Achievement highlights

## 🚀 Quick Start

1. **For TenderBot:**
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

2. **For Portfolio:**
   - Just open `portfolio.html` in any modern web browser

## 📧 Contact

For questions or collaboration opportunities, please use the contact form in the portfolio or reach out via email.

---

**Note:** Both projects are now fully in English with proper LTR (left-to-right) text direction.
