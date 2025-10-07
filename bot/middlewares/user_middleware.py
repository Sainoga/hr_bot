from aiogram import BaseMiddleware
from typing import Callable, Dict, Any, Awaitable
from aiogram.types import Message

class UserMiddleware(BaseMiddleware):
    async def __call__(
            self,
            handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
            event: Message,
            data: Dict[str, Any],
    ) -> Any:
        #место для доп логики (проверка прав, логированик и тд.)
        print(f"Пользователь {event.from_user.id} отправил сообщение")
        return await handler(event, data)