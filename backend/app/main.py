from fastapi import FastAPI
from app.db.database import connect_to_mongo, disconnect_from_mongo, get_database
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting application and connecting to MongoDB...")
    await connect_to_mongo()
    yield
    await disconnect_from_mongo()
    print("Application shutdown and disconnected from MongoDB.")

app = FastAPI(title="Encore Backend API", lifespan=lifespan)


@app.get("/")
async def root():
    return{"message": "Welcome to the Encore Backend API!"}


@app.get("/health")
async def database_health():
    db = get_database()
    if db is None:
        return {"status": "Database not connected"}
    try:
        await db.command("ping")
        return {"status": "Database connected"}
    except Exception as e:
        return {"status": "Database connection error", "error": str(e)}

# Database Endpoints
@app.get("/database/collections")
async def list_collections():
    db = get_database()
    collections = await db.list_collection_names()
    return {"collections:": collections}

@app.put("/database/test-insert")
async def test_insert():
    db = get_database()

    result = await db["users"].insert_one({
        "username": "nicoanimal",
        "password": "ooogaaaboooga"
    })

    return {"inserted_id": str(result.inserted_id)}

@app.delete("/database/test-delete")
async def test_delete():
    db = get_database()

    result = await db["users"].delete_one({
        "username": "nicoanimal",
        "password": "ooogaaaboooga"
    })

    return {"deleted": result.deleted_count}