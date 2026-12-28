import asyncio
import logging
import os
import random
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from dotenv import load_dotenv

from books import format_book, random_book
from library import ADDRESS, LIBRARY_TZ, MAP_URL, PHONE, WEBSITE, hours_text, is_open_now
from quotes import QUOTES
from storage import Storage
from texts import TEXTS

load_dotenv()

logging.basicConfig(level=logging.INFO)
LOG = logging.getLogger(__name__)

bot = Bot(os.environ["BOT_TOKEN"])
dp = Dispatcher()
storage = Storage(os.environ.get("DATABASE_PATH", "library_bot.db"))

LANGUAGE_NAMES = {"be": "Беларуская", "ru": "Русский", "en": "English", "uk": "Українська", "pl": "Polski"}


def text(lang: str, key: str) -> str:
    return TEXTS.get(lang, TEXTS["ru"])[key]


def random_quote(lang: str) -> str:
    return random.choice(QUOTES.get(lang) or QUOTES["ru"])


def back_keyboard(lang: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=text(lang, "back"), callback_data="menu")
    return builder.as_markup()


def main_menu(lang: str, subscribed: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=text(lang, "address"), callback_data="address")
    builder.button(text=text(lang, "hours"), callback_data="hours")
    builder.button(text=text(lang, "phone"), callback_data="phone")
    builder.button(text=text(lang, "website"), callback_data="website")
    builder.button(text=text(lang, "map"), callback_data="map")
    builder.button(text=text(lang, "status"), callback_data="status")
    builder.button(text=text(lang, "quote"), callback_data="quote")
    builder.button(text=text(lang, "books"), callback_data="books")
    if subscribed:
        builder.button(text=text(lang, "unsubscribe"), callback_data="unsubscribe")
    else:
        builder.button(text=text(lang, "subscribe"), callback_data="subscribe")
    builder.button(text=text(lang, "language"), callback_data="language")
    builder.adjust(1)
    return builder.as_markup()


def language_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for code, name in LANGUAGE_NAMES.items():
        builder.button(text=name, callback_data=f"lang:{code}")
    builder.adjust(2)
    return builder.as_markup()


@dp.message(CommandStart())
async def start(message: Message):
    chat_id = message.chat.id
    lang = storage.get_language(chat_id)
    await message.answer(
        f"{text(lang, 'greeting')}\n\n{text(lang, 'choose')}",
        reply_markup=main_menu(lang, storage.is_subscribed(chat_id)),
    )


@dp.message(Command("quote"))
async def quote_command(message: Message):
    lang = storage.get_language(message.chat.id)
    await message.answer(random_quote(lang))


@dp.message(Command("subscribe"))
async def subscribe_command(message: Message):
    chat_id = message.chat.id
    storage.set_subscribed(chat_id, True)
    lang = storage.get_language(chat_id)
    await message.answer(text(lang, "subscribed"))


@dp.message(Command("unsubscribe"))
async def unsubscribe_command(message: Message):
    chat_id = message.chat.id
    storage.set_subscribed(chat_id, False)
    lang = storage.get_language(chat_id)
    await message.answer(text(lang, "unsubscribed"))


@dp.message(Command("lang"))
async def lang_command(message: Message):
    await message.answer(text(storage.get_language(message.chat.id), "language"), reply_markup=language_keyboard())


@dp.callback_query(F.data == "menu")
async def menu(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    lang = storage.get_language(chat_id)
    await callback.message.edit_text(
        text(lang, "choose"),
        reply_markup=main_menu(lang, storage.is_subscribed(chat_id)),
    )
    await callback.answer()


@dp.callback_query(F.data == "address")
async def address(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(
        f"{text(lang, 'address')}: {ADDRESS[lang]}", reply_markup=back_keyboard(lang)
    )
    await callback.answer()


@dp.callback_query(F.data == "hours")
async def hours(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(hours_text(lang), reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "phone")
async def phone(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(PHONE, reply_markup=back_keyboard(lang))
    await callback.answer()



@dp.callback_query(F.data == "website")
async def website(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(
        f"{text(lang, 'website_msg')}\n{WEBSITE}", reply_markup=back_keyboard(lang)
    )
    await callback.answer()


@dp.callback_query(F.data == "map")
async def map_link(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(
        f"{text(lang, 'address')}: {ADDRESS[lang]}\n{MAP_URL}", reply_markup=back_keyboard(lang)
    )
    await callback.answer()


@dp.callback_query(F.data == "status")
async def status(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    key = "open" if is_open_now(datetime.now(LIBRARY_TZ)) else "closed"
    await callback.message.edit_text(text(lang, key), reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "quote")
async def quote(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(random_quote(lang), reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "books")
async def book_of_day(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(
        format_book(random_book(), lang), reply_markup=back_keyboard(lang)
    )
    await callback.answer()


@dp.callback_query(F.data == "subscribe")
async def subscribe(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    storage.set_subscribed(chat_id, True)
    lang = storage.get_language(chat_id)
    await callback.message.edit_text(text(lang, "subscribed"), reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "unsubscribe")
async def unsubscribe(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    storage.set_subscribed(chat_id, False)
    lang = storage.get_language(chat_id)
    await callback.message.edit_text(text(lang, "unsubscribed"), reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "language")
async def language(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await callback.message.edit_text(text(lang, "language"), reply_markup=language_keyboard())
    await callback.answer()


@dp.callback_query(F.data.startswith("lang:"))
async def pick_language(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    lang = callback.data.split(":", 1)[1]
    storage.set_language(chat_id, lang)
    await callback.message.edit_text(
        text(lang, "language_changed"),
        reply_markup=main_menu(lang, storage.is_subscribed(chat_id)),
    )
    await callback.answer()


async def send_daily_quotes():
    for chat_id, lang in storage.subscribers():
        try:
            await bot.send_message(chat_id, f"{text(lang, 'daily_quote')}\n\n{random_quote(lang)}")
        except Exception:
            LOG.exception("Failed to send daily quote to %s", chat_id)


async def main():
    scheduler = AsyncIOScheduler(timezone=LIBRARY_TZ)
    scheduler.add_job(
        send_daily_quotes,
        CronTrigger(
            hour=int(os.environ.get("QUOTE_HOUR", "9")),
            minute=int(os.environ.get("QUOTE_MINUTE", "0")),
        ),
    )
    scheduler.start()
    LOG.info("Bot started, daily quotes at %s:%s", os.environ.get("QUOTE_HOUR", "9"), os.environ.get("QUOTE_MINUTE", "0"))
    try:
        await dp.start_polling(bot)
    finally:
        scheduler.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
