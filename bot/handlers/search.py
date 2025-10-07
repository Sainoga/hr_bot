from re import search

from aiogram import Router, types, F
from aiogram.filters import Command
from bot.services.keyboard_builder import create_vacancies_keyboard

search_router = Router()

@search_router.message(Command('search'))
async def search_handler(message: types.Message):
    """Поиск вакансий"""
    keyboard = create_vacancies_keyboard()

    vacancies = [
        "🚀 Senior Python Developer\n🏢 TechCorp\n💰 200-300к\n📍 Москва",
        "💼 Data Scientist\n🏢 DataLabs\n💰 180-250к\n📍 Удаленно",
        "🔧 ML Engineer\n🏢 AIStartup\n💰 220-280к\n📍 СПб"
    ]

    responce = "🎯 Найденные вакансии:\n\n" + "\n\n".join(vacancies)
    await message.reply(responce, reply_markup=keyboard)


async def apply_handler(callback: types.CallbackQuery):
    """Обработка отклика на вакансию"""
    vacancy_id = callback.data.split("_")[1]
    await callback.message.answer(f"📝 Заявка на вакансию {vacancy_id} отправлена!")

@search_router.callback_query(F.data.startswith("details_"))
async def details_handler(callback: types.CallbackQuery):
    """Подробности о вакансии"""
    vacancy_id = callback.data.split("_")[1]
    await callback.message.answer(f"📋 Детали вакансии {vacancy_id}:\n\nОписание временно недоступно")
