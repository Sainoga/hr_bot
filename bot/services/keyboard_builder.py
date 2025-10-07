from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def create_vacancies_keyboard() -> InlineKeyboardMarkup:
    """Создает клавиатуру с вакансиями"""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_1"),
            InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_1"),
        ]
        [
            InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_2"),
            InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_2"),
        ]
        [
            InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_3"),
            InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_3"),
        ]
    ])
