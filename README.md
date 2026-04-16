# Amit Consultancy - Professional HR Website

A modern, professional HR consultancy website built with **Python FastAPI + Jinja2 Templates**.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110.1-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

### 📄 **3 Complete Pages:**

**Home Page:**
- Hero section with compelling CTAs
- Client logos showcase
- Services overview (IT, Executive, HR Consulting)
- Client testimonials with ratings
- Company statistics

**About Us Page:**
- Company overview
- Mission & Vision statements
- Core values (4 pillars)
- Journey timeline (2008-2024)
- Leadership team profiles

**Contact Page:**
- Contact information cards
- Working contact form
- Office location map
- FAQ section (6 questions)

**Additional Features:**
- Floating WhatsApp button
- Responsive design (mobile/tablet/desktop)
- MongoDB integration for contact form
- Professional animations & transitions

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **Templates:** Jinja2
- **Styling:** Tailwind CSS (CDN)
- **Icons:** Lucide Icons (CDN)
- **Database:** MongoDB
- **Deployment:** Render/Railway/Heroku compatible

## 📦 Installation

### Prerequisites

- Python 3.9+
- MongoDB (local or Atlas)
- Git

### Setup Instructions

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/amit-consultancy-website.git
cd amit-consultancy-website

# 2. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your MongoDB URL

# 5. Run the application
python server_final.py

# 6. Open browser
# http://localhost:8001
```

## ⚙️ Configuration

Create `.env` file:

```env
MONGO_URL="mongodb://localhost:27017"
DB_NAME="amit_consultancy"
PORT=8001
```

For MongoDB Atlas:
```env
MONGO_URL="mongodb+srv://username:password@cluster.mongodb.net/"
```

## 🚀 Deployment

### Deploy to Render

1. Push code to GitHub
2. Go to [render.com](https://render.com)
3. New Web Service → Connect GitHub
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn server_final:app --host 0.0.0.0 --port $PORT`
   - **Environment Variables:**
     - `MONGO_URL`: Your MongoDB connection string
     - `DB_NAME`: `amit_consultancy`

### Deploy to Railway

1. Push to GitHub
2. Go to [railway.app](https://railway.app)
3. New Project → Deploy from GitHub
4. Add environment variables
5. Deploy automatically

## 📂 Project Structure

```
amit-consultancy-website/
├── server_final.py              # Main FastAPI application
├── requirements.txt             # Python dependencies
├── .env.example                # Environment template
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
├── templates/
│   ├── base_simple.html        # Base template (nav/footer)
│   └── pages/
│       ├── home_enhanced.html   # Home page
│       ├── about_enhanced.html  # About page
│       └── contact_enhanced.html # Contact page
└── static/
    ├── css/                    # Custom CSS (if needed)
    ├── js/                     # Custom JavaScript
    └── images/                 # Your images
```

## 🎨 Customization

### Change Colors

Find and replace in all template files:
- `blue-600` → `your-color-600`
- `blue-700` → `your-color-700`

### Update Content

1. **Company Info:** Edit `templates/base_simple.html`
2. **Home Page:** Edit `templates/pages/home_enhanced.html`
3. **About Page:** Edit `templates/pages/about_enhanced.html`
4. **Contact Page:** Edit `templates/pages/contact_enhanced.html`

### WhatsApp Number

Update in `templates/base_simple.html`:
```html
<a href="https://wa.me/YOUR_NUMBER?text=...">
```

### Add Images

Place images in `static/images/` and update URLs:
```html
<img src="/static/images/your-image.jpg">
```

## 📝 Features Details

| Feature | Description |
|---------|-------------|
| **SEO-Friendly** | Server-side rendering for better SEO |
| **Responsive** | Mobile-first design |
| **Fast** | Lightweight with CDN assets |
| **Database** | MongoDB for contact form storage |
| **Professional** | Modern UI with animations |

## 🧪 Testing

```bash
# Test locally
python server_final.py

# Visit pages
http://localhost:8001/          # Home
http://localhost:8001/about     # About
http://localhost:8001/contact   # Contact

# Test contact form
# Fill form → Submit → Check MongoDB
```

## 📞 Support

- **Email:** info@amitconsultancy.com
- **Phone:** +91 98765 43210
- **WhatsApp:** +91 98765 43210

## 📄 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- FastAPI framework
- Tailwind CSS
- Lucide Icons
- Unsplash (sample images)

---

**Built with ❤️ using Python and FastAPI**

For more information, visit [your-website.com](https://your-website.com)
