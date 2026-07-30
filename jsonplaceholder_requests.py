
import aiohttp

USERS_DATA_URL = "https://jsonplaceholder.typicode.com/users"
POSTS_DATA_URL = "https://jsonplaceholder.typicode.com/posts"


async def fetch_json(session: aiohttp.ClientSession, url: str) -> dict | list:
    """Базовая функция для запроса и возврата JSON."""
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.json()

async def get_users():
    async with aiohttp.ClientSession() as session:
        return await fetch_json(session, USERS_DATA_URL)

async def get_posts():
    async with aiohttp.ClientSession() as session:
        return await fetch_json(session, POSTS_DATA_URL)