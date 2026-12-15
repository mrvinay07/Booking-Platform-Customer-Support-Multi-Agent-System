from app.config import settings
from app.db import init

print(settings.aws_access_key_id)

init()
