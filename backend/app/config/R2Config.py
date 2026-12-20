import os

R2_ACCOUNT_ID = os.getenv("R2_ACCOUNT_ID")
R2_ACCESS_KEY_ID = os.getenv("R2_ACCESS_KEY_ID")
R2_SECRET_ACCESS_KEY = os.getenv("R2_SECRET_ACCESS_KEY")
R2_BUCKET = os.getenv("R2_BUCKET")

for _name, _value in (
    ("R2_ACCOUNT_ID", R2_ACCOUNT_ID),
    ("R2_ACCESS_KEY_ID", R2_ACCESS_KEY_ID),
    ("R2_SECRET_ACCESS_KEY", R2_SECRET_ACCESS_KEY),
    ("R2_BUCKET", R2_BUCKET),
):
    if not _value:
        raise RuntimeError(f"{_name} is not set")

# Presigned URLs only work against the S3 endpoint, not the public custom domain.
R2_ENDPOINT_URL = f"https://{R2_ACCOUNT_ID}.r2.cloudflarestorage.com"

# Lifetime of presigned GET/PUT URLs, in seconds.
R2_PRESIGN_EXPIRES_SECONDS = int(os.getenv("R2_PRESIGN_EXPIRES_SECONDS", "900"))
