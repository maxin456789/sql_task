
import asyncio
from models import Base, engine, async_session_maker, User, Post
from jsonplaceholder_requests import get_users, get_posts

#функции добавления данных в таблицу
async def save_users(session, users_data: list):
    for user_raw in users_data:
        user = User(
            id=user_raw["id"],
            name=user_raw["name"],
            username=user_raw["username"],
            email=user_raw["email"]
        )
        session.add(user)
    await session.commit()

async def save_posts(session, posts_data: list):
    for post_raw in posts_data:
        post = Post(
            id=post_raw["id"],
            user_id=post_raw["userId"],
            title=post_raw["title"],
            body=post_raw["body"]
        )
        session.add(post)
    await session.commit()


async def async_main():
    # создание таблиц
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Получение данных
    users_data, posts_data = await asyncio.gather(
        get_users(),
        get_posts()
    )

    # сохранения данных в таблицы
    async with async_session_maker() as session:
        await save_users(session, users_data)
        await save_posts(session, posts_data)


def main():
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
