from aiogram import Bot, Dispatcher
from decouple import config

token_bot = config("TOKEN_BOT")

bot = Bot(token=token_bot)

dp = Dispatcher()