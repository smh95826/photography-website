from typing import Any, Iterable

from app.config.CloudinaryConfig import CLOUDINARY_CLOUD_NAME
from app.model.MediaAssetEntity import MediaAssetEntity
from app.schema.MediaAssetSchema import MediaPublic

# Key that marks an image reference inside CMS JSON (pages.published_content).
MEDIA_REF_KEY = "media_asset_id"


def to_media_public(asset: MediaAssetEntity | None) -> MediaPublic | None:
    """Build the public view of an asset. Only public ('upload') assets are exposed here;
    authenticated assets need signed URLs and belong to client galleries, so they return None."""
    if asset is None or asset.delivery_type != "upload":
        return None
    url = (f"https://res.cloudinary.com/{CLOUDINARY_CLOUD_NAME}/{asset.resource_type}"
           f"/upload/f_auto,q_auto/{asset.cloudinary_public_id}")
    return MediaPublic(
        media_asset_id=asset.media_asset_id,
        url=url,
        width_px=asset.width_px,
        height_px=asset.height_px,
        alt_text=asset.alt_text,
    )


def to_media_public_list(assets: Iterable[MediaAssetEntity]) -> list[MediaPublic]:
    return [m for m in (to_media_public(a) for a in assets) if m is not None]


def collect_media_ids(content: Any) -> set[int]:
    """Walk CMS JSON and collect every integer stored under the 'media_asset_id' key."""
    found: set[int] = set()
    if isinstance(content, dict):
        for key, value in content.items():
            if key == MEDIA_REF_KEY and isinstance(value, int) and not isinstance(value, bool):
                found.add(value)
            else:
                found |= collect_media_ids(value)
    elif isinstance(content, list):
        for item in content:
            found |= collect_media_ids(item)
    return found
