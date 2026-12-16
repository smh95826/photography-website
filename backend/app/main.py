from fastapi import FastAPI
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.config.RateLimit import limiter
from app.controller import (
    BlogController,
    InquiryController,
    PackageController,
    PageController,
    PortfolioController,
    SiteController,
    TestimonialController,
)

app = FastAPI(title="Photography Website API")

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(PageController.router)
app.include_router(SiteController.router)
app.include_router(PortfolioController.router)
app.include_router(TestimonialController.router)
app.include_router(PackageController.router)
app.include_router(BlogController.router)
app.include_router(InquiryController.router)
