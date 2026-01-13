from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings

# Import models here to initialize them with Beanie
from app.models.user import User
from app.models.task import AgentTask

async def init_db():
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    
    # We will pass the specific models to document_models later once they are created
    await init_beanie(database=client[settings.MONGODB_DB_NAME], document_models=[User, AgentTask])

async def get_db_client():
    return AsyncIOMotorClient(settings.MONGODB_URL)
