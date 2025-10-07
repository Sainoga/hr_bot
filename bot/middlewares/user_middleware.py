from aiogram import BaseMiddleware
from typing import Callable, Dict, Any, Awaitable
from aiogram.types import Message, Update


class UserMiddleware(BaseMiddleware):
    async def __call__(
            self,
            handler: Callable[[Update, Dict[str, Any]], Awaitable[Any]],
            event: Update,
            data: Dict[str, Any]
    ) -> Any:
        # Проверяем тип события и наличие пользователя
        if hasattr(event, 'message') and event.message and hasattr(event.message, 'from_user'):
            user_id = event.message.from_user.id
            print(f"Пользователь {user_id} отправил сообщение")
        elif hasattr(event, 'callback_query') and event.callback_query and hasattr(event.callback_query, 'from_user'):
            user_id = event.callback_query.from_user.id
            print(f"Пользователь {user_id} нажал кнопку")
        else:
            print(f"Событие типа: {event.event_type}")

        return await handler(event, data)