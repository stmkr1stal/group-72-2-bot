import asyncio
import logging
from handlers import commands, echo, fsm_add_products, fsm_hm
from config import bot, dp


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_hm.router_fsm_hm)

# Эхо
dp.include_router(router=echo.router_echo)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))