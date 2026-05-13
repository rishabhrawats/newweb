from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Project Umeed content models
class Category(BaseModel):
    slug: str
    name: str
    tagline: str
    description: str
    story_tag: str
    visual_key: str


class Product(BaseModel):
    slug: str
    name: str
    category_slug: str
    category: str
    price: int
    story_tag: str
    short_description: str
    emotional_description: str
    practical_use_case: str
    material_details: str
    sustainability_note: str
    artisan_story: str
    care_instructions: str
    stock_status: str
    gifting_suitability: str
    visual_key: str
    hero: bool = False
    related_slugs: List[str] = Field(default_factory=list)


class OrderItem(BaseModel):
    slug: str
    name: str
    price: int
    quantity: int = Field(gt=0, le=50)


class OrderCreate(BaseModel):
    customer_name: str
    email: str
    phone: str
    city: str
    items: List[OrderItem]
    message: Optional[str] = None
    order_mode: str = "cart_whatsapp_confirmation"


class OrderResponse(BaseModel):
    id: str
    status: str
    total: int
    item_count: int
    whatsapp_message: str
    created_at: str


class InquiryCreate(BaseModel):
    inquiry_type: str
    name: str
    email: str
    phone: str
    organization: Optional[str] = None
    message: str


class InquiryResponse(BaseModel):
    id: str
    status: str
    inquiry_type: str
    created_at: str


class ContactConfig(BaseModel):
    whatsapp_number: str
    instagram_handle: str
    email: str


CATEGORIES = [
    {
        "slug": "tote-bags",
        "name": "Tote Bags",
        "tagline": "For everyday movement, handcrafted with stories that travel with you.",
        "description": "Spacious, refined textile totes for work, travel, gifting, college, boutique lifestyle and conscious shopping.",
        "story_tag": "Women-made",
        "visual_key": "tote",
    },
    {
        "slug": "pouches",
        "name": "Pouches",
        "tagline": "Elegant everyday organisers made with cultural textures and conscious detail.",
        "description": "Compact handmade organisers for cosmetics, travel essentials, stationery and thoughtful gifting.",
        "story_tag": "Eco-conscious",
        "visual_key": "pouch",
    },
    {
        "slug": "keychains",
        "name": "Keychains",
        "tagline": "Small pieces of craft that carry meaning wherever you go.",
        "description": "Textile-led everyday accents created to make heritage visible in small, memorable ways.",
        "story_tag": "Handcrafted in Kutch",
        "visual_key": "keychain",
    },
    {
        "slug": "pencil-boxes",
        "name": "Pencil Boxes",
        "tagline": "Functional, vibrant, and handcrafted for creative minds.",
        "description": "Durable textile cases for students, artists, desk essentials and meaningful school gifting.",
        "story_tag": "Craft with purpose",
        "visual_key": "pencil",
    },
]


PRODUCTS = [
    {
        "slug": "umeed-heritage-tote",
        "name": "The Umeed Heritage Tote",
        "category_slug": "tote-bags",
        "category": "Tote Bags",
        "price": 1850,
        "story_tag": "Signature tote",
        "short_description": "A spacious handcrafted textile tote made for conscious modern living.",
        "emotional_description": "The Umeed Tote is a handcrafted everyday bag made with Kutch-inspired textile detail and designed for conscious modern living. Spacious, elegant, and meaningful, it carries more than your essentials. It carries the story of women artisans building independence through craft.",
        "practical_use_case": "Ideal for work, travel, college, sustainable shopping, boutique styling and premium gifting.",
        "material_details": "Handcrafted textile panels, reinforced cotton lining, durable handle finish and locally sourced trims wherever possible.",
        "sustainability_note": "Created in small batches through handmade production, with reduced dependence on mass-produced accessories and a plastic-free packaging approach.",
        "artisan_story": "Made by women artisans from Kutch who bring cultural memory, colour sensibility and patient hand-finishing into every piece.",
        "care_instructions": "Spot clean gently with mild soap. Air dry in shade. Store flat or lightly folded.",
        "stock_status": "In stock",
        "gifting_suitability": "Excellent for festive gifting, corporate hampers, travel gifts and conscious luxury bundles.",
        "visual_key": "tote",
        "hero": True,
        "related_slugs": ["desert-dawn-tote", "market-day-tote", "archive-pouch"],
    },
    {
        "slug": "desert-dawn-tote",
        "name": "Desert Dawn Tote",
        "category_slug": "tote-bags",
        "category": "Tote Bags",
        "price": 1650,
        "story_tag": "Kutch-inspired",
        "short_description": "A warm, understated tote for everyday movement and meaningful gifting.",
        "emotional_description": "A refined textile tote inspired by the quiet warmth of Kutch mornings, designed for buyers who value craft, utility and story in one piece.",
        "practical_use_case": "Perfect for everyday carry, office files, market visits, workshops and weekend travel.",
        "material_details": "Textile body with cotton lining, hand-finished seams and sturdy handles.",
        "sustainability_note": "Small-batch handmade production supports longevity and reduces reliance on disposable accessories.",
        "artisan_story": "Each tote reflects the collective skill of women artisans translating local textile language into modern utility.",
        "care_instructions": "Spot clean only. Avoid harsh soaking. Dry naturally away from direct sunlight.",
        "stock_status": "Pre-order",
        "gifting_suitability": "Suitable for conscious fashion gifting, boutique retail curation and international souvenir hampers.",
        "visual_key": "tote-alt",
        "related_slugs": ["umeed-heritage-tote", "threadline-pouch", "craftnote-pencil-box"],
    },
    {
        "slug": "market-day-tote",
        "name": "Market Day Tote",
        "category_slug": "tote-bags",
        "category": "Tote Bags",
        "price": 1450,
        "story_tag": "Everyday carry",
        "short_description": "A dependable handmade tote for daily errands, books and sustainable shopping.",
        "emotional_description": "An everyday textile carryall shaped for conscious routines, from morning errands to creative workdays.",
        "practical_use_case": "Works beautifully for grocery runs, books, laptop sleeves, craft classes and daily city movement.",
        "material_details": "Durable textile shell, reinforced stitching and soft cotton interior.",
        "sustainability_note": "Made to be used repeatedly as an alternative to mass-produced shopping bags.",
        "artisan_story": "Crafted through patient handwork by women artisans building direct access to wider markets.",
        "care_instructions": "Wipe gently and air dry. Keep away from bleach and machine wash cycles.",
        "stock_status": "In stock",
        "gifting_suitability": "A practical and meaningful gift for colleagues, students and conscious shoppers.",
        "visual_key": "tote-market",
        "related_slugs": ["umeed-heritage-tote", "mirrorwork-keychain", "archive-pouch"],
    },
    {
        "slug": "archive-pouch",
        "name": "Archive Pouch",
        "category_slug": "pouches",
        "category": "Pouches",
        "price": 650,
        "story_tag": "Everyday organiser",
        "short_description": "A compact textile pouch for daily essentials with a quiet craft story.",
        "emotional_description": "A refined pouch designed to organise the small things you carry every day while keeping handmade textile culture close.",
        "practical_use_case": "Use it for cosmetics, cables, travel documents, stationery or handbag organisation.",
        "material_details": "Handcrafted textile surface, cotton lining and secure zipper closure.",
        "sustainability_note": "Designed for repeated use and created in small craft-led batches.",
        "artisan_story": "Women artisans finish each pouch with attention to proportion, texture and everyday usability.",
        "care_instructions": "Spot clean gently. Do not wring. Air dry flat.",
        "stock_status": "In stock",
        "gifting_suitability": "Ideal for festive hampers, bridesmaid gifts, travel sets and boutique add-ons.",
        "visual_key": "pouch",
        "related_slugs": ["threadline-pouch", "umeed-heritage-tote", "mirrorwork-keychain"],
    },
    {
        "slug": "threadline-pouch",
        "name": "Threadline Pouch",
        "category_slug": "pouches",
        "category": "Pouches",
        "price": 720,
        "story_tag": "Conscious detail",
        "short_description": "A polished handmade pouch with subtle textile geometry.",
        "emotional_description": "A small but considered piece that brings cultural texture into daily organisation and premium gifting.",
        "practical_use_case": "Perfect for travel sets, desk organisation, gifting hampers and handbag essentials.",
        "material_details": "Textile exterior, cotton-lined interior, hand-finished zipper detail.",
        "sustainability_note": "Made in thoughtful batches to value craft labour and product longevity.",
        "artisan_story": "A collective of women makers contribute patient stitching and fabric finishing to each piece.",
        "care_instructions": "Clean with a damp cloth. Dry in shade. Avoid overstuffing.",
        "stock_status": "Pre-order",
        "gifting_suitability": "Strong choice for premium corporate gifting and wedding hamper sets.",
        "visual_key": "pouch-alt",
        "related_slugs": ["archive-pouch", "desert-dawn-tote", "craftnote-pencil-box"],
    },
    {
        "slug": "mirrorwork-keychain",
        "name": "Mirrorwork Keychain",
        "category_slug": "keychains",
        "category": "Keychains",
        "price": 280,
        "story_tag": "Small craft, strong meaning",
        "short_description": "A handcrafted textile accent made to carry culture in miniature form.",
        "emotional_description": "A small everyday object that turns keys, bags and hampers into a quiet expression of handmade culture.",
        "practical_use_case": "Use as a key holder, bag charm, return gift, event token or souvenir.",
        "material_details": "Textile offcuts, thread detailing and metal key ring hardware.",
        "sustainability_note": "A considered way to transform textile remnants into meaningful accessories.",
        "artisan_story": "Women makers create each piece with attention to colour placement, finishing and daily durability.",
        "care_instructions": "Keep dry. Wipe hardware gently. Store away from sharp objects.",
        "stock_status": "In stock",
        "gifting_suitability": "Excellent for bulk event gifts, souvenir sets and conscious brand activations.",
        "visual_key": "keychain",
        "related_slugs": ["market-day-tote", "archive-pouch", "craftnote-pencil-box"],
    },
    {
        "slug": "craftnote-pencil-box",
        "name": "Craftnote Pencil Box",
        "category_slug": "pencil-boxes",
        "category": "Pencil Boxes",
        "price": 540,
        "story_tag": "For creative minds",
        "short_description": "A handcrafted textile case for stationery, art tools and meaningful school gifting.",
        "emotional_description": "A functional textile pencil box that brings handmade detail to everyday creativity and learning.",
        "practical_use_case": "Useful for stationery, art brushes, desk tools, school supplies and compact travel storage.",
        "material_details": "Textile shell, cotton lining, zipper closure and reinforced rectangular structure.",
        "sustainability_note": "Designed to last beyond a season and reduce dependence on disposable plastic stationery cases.",
        "artisan_story": "Women artisans shape each piece with careful stitching and a sense of practical craft utility.",
        "care_instructions": "Spot clean. Air dry. Avoid heavy liquid exposure.",
        "stock_status": "In stock",
        "gifting_suitability": "Thoughtful for student hampers, children’s gifting, creative workshops and brand events.",
        "visual_key": "pencil",
        "related_slugs": ["mirrorwork-keychain", "threadline-pouch", "market-day-tote"],
    },
]


CONTACT_CONFIG = {
    "whatsapp_number": "+91 00000 00000",
    "instagram_handle": "@projectumeed",
    "email": "hello@projectumeed.in",
}

# Add routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Project Umeed API is ready"}


@api_router.get("/categories", response_model=List[Category])
async def get_categories():
    return CATEGORIES


@api_router.get("/products", response_model=List[Product])
async def get_products(category: Optional[str] = None):
    if category:
        return [product for product in PRODUCTS if product["category_slug"] == category]
    return PRODUCTS


@api_router.get("/products/{slug}", response_model=Product)
async def get_product(slug: str):
    if slug == "umeed-craft":
        slug = "umeed-heritage-tote"
    product = next((item for item in PRODUCTS if item["slug"] == slug), None)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@api_router.get("/contact-config", response_model=ContactConfig)
async def get_contact_config():
    return CONTACT_CONFIG


@api_router.get("/impact")
async def get_impact():
    return {
        "headline": "Impact You Can Carry",
        "metrics": [
            {"label": "Women artisans supported", "value": "20"},
            {"label": "Product categories launched", "value": "4"},
            {"label": "Hero category", "value": "Tote Bags"},
            {"label": "Craft origin", "value": "Kutch"},
            {"label": "Market access", "value": "Digital + gifting"},
        ],
    }


@api_router.post("/orders", response_model=OrderResponse)
async def create_order(order: OrderCreate):
    if not order.items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    order_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    total = sum(item.price * item.quantity for item in order.items)
    item_count = sum(item.quantity for item in order.items)
    lines = [f"{item.quantity} x {item.name} (₹{item.price})" for item in order.items]
    whatsapp_message = (
        "Project Umeed order request%0A"
        f"Order ID: {order_id}%0A"
        f"Name: {order.customer_name}%0A"
        f"City: {order.city}%0A"
        f"Items: {'; '.join(lines)}%0A"
        f"Total: ₹{total}%0A"
        "Please confirm availability, shipping and payment details."
    )

    order_doc = order.model_dump()
    order_doc.update(
        {
            "id": order_id,
            "created_at": created_at,
            "status": "whatsapp_confirmation_pending",
            "total": total,
            "item_count": item_count,
        }
    )
    await db.orders.insert_one(order_doc)
    return {
        "id": order_id,
        "status": "whatsapp_confirmation_pending",
        "total": total,
        "item_count": item_count,
        "whatsapp_message": whatsapp_message,
        "created_at": created_at,
    }


@api_router.post("/inquiries", response_model=InquiryResponse)
async def create_inquiry(inquiry: InquiryCreate):
    inquiry_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    inquiry_doc = inquiry.model_dump()
    inquiry_doc.update({"id": inquiry_id, "created_at": created_at, "status": "received"})
    await db.inquiries.insert_one(inquiry_doc)
    return {
        "id": inquiry_id,
        "status": "received",
        "inquiry_type": inquiry.inquiry_type,
        "created_at": created_at,
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()