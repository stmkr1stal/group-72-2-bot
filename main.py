import asyncio
import logging
from handlers import commands, echo, fsm_add_products, fsm_hm
from config import bot, dp
from database import db

async def on_startup():
    await db.init_db()
    await bot.send_message(chat_id=995712956, text='Бот включен!')

dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_hm.router_fsm_hm)

async def on_startup():
    await db.create_table()
    logging.info("База данных успешно подключена!")

# Эхо
dp.include_router(router=echo.router_echo)


dp.startup.register(on_startup)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))