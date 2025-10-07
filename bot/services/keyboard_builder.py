from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def create_vacancies_keyboard():
    """Создание клавиатуры с вакансиями"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            # Первая вакансия
            [
                InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_1"),
                InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_1")
            ],
            # Вторая вакансия
            [
                InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_2"),
                InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_2")
            ],
            # Третья вакансия
            [
                InlineKeyboardButton(text="✅ Откликнуться", callback_data="apply_3"),
                InlineKeyboardButton(text="ℹ️ Подробнее", callback_data="details_3")
            ]
        ]
    )
    return keyboard