from aiogram import Router, types, F
from aiogram.filters import Command
from ..services.keyboard_builder import create_vacancies_keyboard

search_router = Router()


@search_router.message(Command("search"))
async def search_handler(message: types.Message):
    """Поиск вакансий"""
    keyboard = create_vacancies_keyboard()

    vacancies = [
        "🚀 Senior Python Developer\n🏢 TechCorp\n💰 200-300к\n🎯 Match: 87%",
        "💼 Data Scientist\n🏢 DataLabs\n💰 180-250к\n🎯 Match: 92%",
        "🔧 ML Engineer\n🏢 AIStartup\n💰 220-280к\n🎯 Match: 78%"
    ]

    response = "🎯 Найденные вакансии:\n\n" + "\n\n".join(vacancies)
    await message.answer(response, reply_markup=keyboard)


@search_router.callback_query(F.data.startswith("apply_"))
async def apply_handler(callback: types.CallbackQuery):
    """Обработка отклика на вакансию"""
    vacancy_id = callback.data.split("_")[1]
    await callback.message.answer(
        f"📝 Генерирую сопроводительное письмо для вакансии {vacancy_id}..."
    )
    await callback.answer()


@search_router.callback_query(F.data.startswith("details_"))
async def details_handler(callback: types.CallbackQuery):
    """Подробности о вакансии"""
    vacancy_id = callback.data.split("_")[1]
    await callback.message.answer(
        f"📋 Детали вакансии {vacancy_id}..."
    )
    await callback.answer()