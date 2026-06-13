import os
from dotenv import load_dotenv
import redis.asyncio as redis

load_dotenv()

async def get_redis_db():
    redis_db = redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        decode_responses=True
    )
    
    try:
        yield redis_db
    finally:
        await redis_db.aclose()