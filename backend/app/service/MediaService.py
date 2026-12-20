import boto3
from botocore.config import Config

from app.config import R2Config
from app.model.MediaAssetEntity import MediaAssetEntity
from app.schema.GallerySchema import GalleryPublicImage

_client = None


def _r2_client():
    """S3-compatible client for R2, created on first use."""
    global _client
    if _client is None:
        _client = boto3.client(
            "s3",
            endpoint_url=R2Config.R2_ENDPOINT_URL,
            aws_access_key_id=R2Config.R2_ACCESS_KEY_ID,
            aws_secret_access_key=R2Config.R2_SECRET_ACCESS_KEY,
            region_name="auto",
            config=Config(signature_version="s3v4"),
        )
    return _client


def presign_get(key: str, download_name: str | None = None) -> str:
    """Short-lived URL for reading a private R2 object. Pass download_name to force a download."""
    params = {"Bucket": R2Config.R2_BUCKET, "Key": key}
    if download_name:
        safe = download_name.replace('"', "").replace("\r", "").replace("\n", "")
        params["ResponseContentDisposition"] = f'attachment; filename="{safe}"'
    return _r2_client().generate_presigned_url(
        "get_object", Params=params, ExpiresIn=R2Config.R2_PRESIGN_EXPIRES_SECONDS
    )


def presign_put(key: str, content_type: str) -> str:
    """Short-lived URL the browser uses to upload one object straight to R2."""
    return _r2_client().generate_presigned_url(
        "put_object",
        Params={"Bucket": R2Config.R2_BUCKET, "Key": key, "ContentType": content_type},
        ExpiresIn=R2Config.R2_PRESIGN_EXPIRES_SECONDS,
    )


def to_gallery_public_image(asset: MediaAssetEntity) -> GalleryPublicImage:
    """Client-gallery view of an asset: presigned thumbnail for the grid, presigned original for full view."""
    return GalleryPublicImage(
        media_asset_id=asset.media_asset_id,
        url=presign_get(asset.storage_key),
        thumbnail_url=presign_get(asset.thumbnail_key),
        download_url=presign_get(asset.storage_key, download_name=asset.file_name),
        width_px=asset.width_px,
        height_px=asset.height_px,
        alt_text=asset.alt_text,
    )
