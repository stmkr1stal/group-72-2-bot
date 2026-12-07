from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database.db import add_product_db

router_fsm = Router()


class AddProduct(StatesGroup):
    name = State()
    price = State()
    description = State()
    photo = State()


@router_fsm.message(Command("add_product"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название товара:")
    await state.set_state(AddProduct.name)


@router_fsm.message(AddProduct.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите цену товара:")
    await state.set_state(AddProduct.price)


@router_fsm.message(AddProduct.price)
async def add_price(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Цена должна быть числом! Введите цену ещё раз:")
        return

    await state.update_data(price=int(message.text))
    await message.answer("Введите описание товара:")
    await state.set_state(AddProduct.description)


@router_fsm.message(AddProduct.description)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer("Отправьте фото товара:")
    await state.set_state(AddProduct.photo)


@router_fsm.message(AddProduct.photo, F.photo)
async def add_photo(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo[-1].file_id)
    data = await state.get_data()

    await add_product_db(
        name=data["name"],
        price=data["price"],
        description=data["description"],
        photo=data["photo"]
    )

    await message.answer_photo(
        photo=data["photo"],
        caption=(
            f"Товар сохранён в базу!\n"
            f"Название - {data['name']}\n"
            f"Цена - {data['price']}\n"
            f"Описание - {data['description']}"
        )
    )

    await state.clear()