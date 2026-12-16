import os

CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
if not CLOUDINARY_CLOUD_NAME:
    raise RuntimeError("CLOUDINARY_CLOUD_NAME is not set")
