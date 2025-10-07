# run_bot.py - точка входа в корне
import os
import asyncio
import sys

# Добавляем текущую директорию в Python path
sys.path.append(os.path.dirname(__file__))

from bot.main import main

if __name__ == "__main__":
    asyncio.run(main())