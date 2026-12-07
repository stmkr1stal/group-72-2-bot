import aiosqlite
from database import queries

path_db = "database/bot.db"


async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_products)
        await conn.commit()
    print('База данных подключена!')


async def add_product_db(name: str, price: int, description: str, photo: str):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, description, photo))
        await conn.commit()
