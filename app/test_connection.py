import asyncpg
import asyncio


async def test_connection():
    try:
        conn = await asyncpg.connect(
            user='postgres',
            password='',  # Replace with your password
            database='fastapi',
            host='localhost'
        )
        print("✅ PostgreSQL connection successful!")
        await conn.close()
    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_connection())
