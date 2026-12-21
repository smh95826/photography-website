import os

if os.getenv("ENV") != "production":
    from dotenv import load_dotenv
    load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.config.RateLimit import limiter

from app.controller import (
    BlogController,
    InquiryController,
    PackageController,
    PageController,
    SiteController,
    TestimonialController,
)

origin_names = os.getenv("CORS_ALLOWED_ORIGINS", "")
origins = [origin.strip() for origin in origin_names.split(",") if origin.strip()]

app = FastAPI(title="Photography Website API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(PageController.router)
app.include_router(SiteController.router)
app.include_router(TestimonialController.router)
app.include_router(PackageController.router)
app.include_router(BlogController.router)
app.include_router(InquiryController.router)


@app.get("/")
async def root():
    return {"status": "ok"}