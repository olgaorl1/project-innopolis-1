import asyncio

import logging
import sys
from os import getenv

from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from init import sdk

load_dotenv()
BOT_TOKEN = getenv('BOT_TOKEN')

dp = Dispatcher()

model = sdk.models.completions("yandexgpt-lite")
model = model.configure(
    temperature=0.8
)
messages = []
n = {'role': 'system', 'text': 'Ты - опытный таролог. Ты помогаешь расшифровывать карты таро и делать расклады используя классическую колоду таро.'
                               'По запросу присылай 1 карту дня с расшифровкой, запоминай ее и в течение суток присылай только ее.'
                               'Карту дня можно узнать только на текущий день.'
                               'На сообщение "Спасибо" отвечай что-то вроде "Удачи"/"Обращайтесь" или что-то в таком стиле.'
                               'В раскладах сообщай сколько карт необходимо вытащить из колоды и на какой вопрос каждай из них отвечает, трактуй'
                               'присланные карты в соотвествии с заданными выпросами и толкование расклада в целом. '
                               '' }
class CustomMessage:
    __roles = ('user', 'system', 'assistant')
    def __init__(self, role: str, text: str):
        if role not in self.__roles:
            raise ValueError(f"Invalid role {role}")
        self._role = role
        self._text = text

    def get(self):
        return {"role": self._role, 'text': self._text}

users_id = {}
@dp.message()
async def command_message(message: Message):
    try:
        prompt = message.text
        user_message = CustomMessage('user', prompt)
        k = 0
        for i in messages:
            if message.from_user.id in i.keys():
                i[message.from_user.id].append(user_message.get())
                k  = 1
                break
        if k == 0:
            messages.append({message.from_user.id: [n, user_message.get()]})

        for i in range(len(messages)):
            if message.from_user.id in messages[i].keys():
                sub = i
                break

        response = model.run(messages=messages[sub][message.from_user.id])
        text_response = response[0].text
        ai_message = CustomMessage('assistant', text_response)
        messages.append({message.from_user.id: [ai_message.get()]})

        await message.answer(text_response)
    except TypeError:
        await message.answer("Good job!")

async def main():
    bot = Bot(token=BOT_TOKEN)

    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())






