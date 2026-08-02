from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings


client = None
database = None

# Create and connect
async def connect_to_mongo():
    global client, database
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    database = client["encore"]

    # check connection with ping
    try:
        await client.admin.command("ping")
        print("Connected to MongoDB")
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        raise e


async def disconnect_from_mongo():
    global client, database
    if client:
        client.close()
        client = None
        database = None

def get_database():
    print(f"Getting database: {database}")
    return database
