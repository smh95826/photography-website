from slowapi import Limiter
from slowapi.util import get_remote_address

# Per-client-IP limiter. Counters live in process memory, so with several container instances
# each instance counts separately. That is enough to stop form spam on a small site.
# Behind a proxy (Cloud Run, a load balancer) uvicorn must run with --proxy-headers so that
# get_remote_address sees the real client IP.
limiter = Limiter(key_func=get_remote_address)

# Public contact form: short burst limit plus an hourly cap.
INQUIRY_LIMIT = "3/minute;10/hour"
