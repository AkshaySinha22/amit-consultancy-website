from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from datetime import datetime
import uuid

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'amit_consultancy')]

# Create the main app
app = FastAPI(title="Amit Consultancy")

# Setup templates and static files
templates = Jinja2Templates(directory=str(ROOT_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(ROOT_DIR / "static")), name="static")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============ WEB PAGE ROUTES ============

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render home page"""
    return templates.TemplateResponse("pages/home_enhanced.html", {"request": request, "year": 2024})

@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    """Render about page"""
    return templates.TemplateResponse("pages/about_enhanced.html", {"request": request, "year": 2024})

@app.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request):
    """Render contact page"""
    return templates.TemplateResponse("pages/contact_enhanced.html", {
        "request": request,
        "success": None,
        "error": None,
        "year": 2024
    })

@app.post("/contact", response_class=HTMLResponse)
async def contact_submit(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    message: str = Form(...)
):
    """Handle contact form submission"""
    try:
        # Save to database
        contact_data = {
            "id": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "phone": phone,
            "message": message,
            "submitted_date": datetime.utcnow().isoformat()
        }
        
        await db.contacts.insert_one(contact_data)
        logger.info(f"Contact form submitted by {name} ({email})")
        
        return templates.TemplateResponse("pages/contact_enhanced.html", {
            "request": request,
            "success": f"Thank you {name}! Your message has been received. We'll contact you within 24 hours.",
            "error": None,
            "year": 2024
        })
    except Exception as e:
        logger.error(f"Error submitting contact form: {e}")
        return templates.TemplateResponse("pages/contact_enhanced.html", {
            "request": request,
            "success": None,
            "error": "Sorry, there was an error. Please try again or call us directly at +91 98765 43210.",
            "year": 2024
        })

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)
