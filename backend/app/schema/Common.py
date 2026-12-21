# Shared validation pieces for the schema files.
from typing import Annotated
from pydantic import StringConstraints

# URL-safe slug: lowercase letters/digits separated by single hyphens.
SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"

# Image path relative to the frontend's public images folder, e.g. "home/hero.webp".
# No leading slash, and no segment may start with a dot, so ".." can't appear as a segment.
# (No lookaheads: pydantic's default regex engine does not support them.)
IMAGE_PATH_PATTERN = r"^[A-Za-z0-9_-][A-Za-z0-9_.-]*(?:/[A-Za-z0-9_-][A-Za-z0-9_.-]*)*$"
ImagePath = Annotated[str, StringConstraints(pattern=IMAGE_PATH_PATTERN, max_length=300)]
