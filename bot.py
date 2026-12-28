import asyncio
import logging
import os
import random
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.exceptions import TelegramForbiddenError, TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, FSInputFile, InlineKeyboardButton, InlineKeyboardMarkup, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
from dotenv import load_dotenv

from books import BOOKS, GENRES, books_by_genre, format_book, genre_label, random_book
from content import ASK_LIBRARIAN_URL, CATALOG_URL, DATABASES_URL, EVENTS_URL, LOCAL_HISTORY_URL, MAP_URL, NEWS_URL, ONLINE_LITERATURE_URL, RESOURCE_URLS, RULES_URL, VIRTUAL_READING_URL, WEBSITE
from feature_texts import FEATURE_TEXTS
from library import ADDRESS, DAYS, DEPARTMENTS, LIBRARY_TZ, PHONE, department_hours_text, is_open_now
from quotes import COMPLIMENTS, LIFE_QUOTES, QUOTES
from site_updates import get_updates
from storage import Storage
from texts import TEXTS

load_dotenv()
logging.basicConfig(level=logging.INFO)
LOG = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it to the .env file before starting the bot.")
bot = Bot(BOT_TOKEN)
dp = Dispatcher()
storage = Storage(os.getenv("DATABASE_PATH", "library_bot.db"))
LANGUAGE_NAMES = {"be":"Беларуская","ru":"Русский","en":"English","uk":"Українська","pl":"Polski"}
DEPARTMENT_KEYS = ("main","fund","art","child","youth","foreign","admin")

def text(lang, key):
    return FEATURE_TEXTS.get(lang, FEATURE_TEXTS["ru"]).get(key, TEXTS.get(lang, TEXTS["ru"]).get(key, key))

def random_quote(lang):
    return random.choice(QUOTES.get(lang) or QUOTES["ru"])

def back_keyboard(lang):
    builder = InlineKeyboardBuilder()
    builder.button(text=text(lang,"back"), callback_data="menu")
    return builder.as_markup()

def main_menu(lang, subscribed):
    builder = InlineKeyboardBuilder()
    for key in ("address","hours","phone","website","catalog","updates","subscriptions","schedule","faq","feedback","review","status","quote","books"):
        builder.button(text=text(lang,key), callback_data=key)
    builder.button(text=text(lang,"language"), callback_data="language")
    builder.adjust(1)
    return builder.as_markup()

def language_keyboard():
    builder = InlineKeyboardBuilder()
    for code, name in LANGUAGE_NAMES.items():
        builder.button(text=name, callback_data=f"lang:{code}")
    builder.adjust(2)
    return builder.as_markup()

def url_keyboard(rows, lang):
    builder = InlineKeyboardBuilder()
    for title, url in rows:
        builder.row(InlineKeyboardButton(text=title, url=url))
    builder.row(InlineKeyboardButton(text=text(lang,"back"), callback_data="menu"))
    return builder.as_markup()

async def safe_edit(message, content, markup, parse_mode=None):
    """Edit a text message, or replace a media message with a text screen."""
    options = {
        "reply_markup": markup,
        "disable_web_page_preview": True,
    }
    if parse_mode is not None:
        options["parse_mode"] = parse_mode

    if message.photo:
        sent_message = await message.answer(content, **options)
        try:
            await message.delete()
        except TelegramBadRequest:
            LOG.warning("Could not delete the previous photo message")
        return sent_message

    return await message.edit_text(content, **options)

@dp.message(CommandStart())
async def start(message: Message):
    chat_id = message.chat.id
    storage.set_feedback_pending(chat_id, False)
    lang = storage.get_language(chat_id)
    caption = f"{text(lang,'greeting')}\n\n{text(lang,'choose')}"
    markup = main_menu(lang, storage.is_subscribed(chat_id))
    start_image = os.getenv("START_IMAGE_PATH", "").strip()
    if start_image and os.path.isfile(start_image):
        await message.answer_photo(FSInputFile(start_image), caption=caption, reply_markup=markup)
    else:
        await message.answer(caption, reply_markup=markup)

@dp.message(Command("quote"))
async def quote_command(message: Message):
    await message.answer(random_quote(storage.get_language(message.chat.id)))

@dp.message(Command("subscribe"))
async def subscribe_command(message: Message):
    storage.set_subscribed(message.chat.id, True)
    await message.answer(text(storage.get_language(message.chat.id),"subscribed"))

@dp.message(Command("unsubscribe"))
async def unsubscribe_command(message: Message):
    storage.set_subscribed(message.chat.id, False)
    await message.answer(text(storage.get_language(message.chat.id),"unsubscribed"))

@dp.message(Command("lang"))
async def lang_command(message: Message):
    lang = storage.get_language(message.chat.id)
    await message.answer(text(lang,"language"), reply_markup=language_keyboard())

@dp.message(Command("feedbacks"))
async def admin_feedbacks(message: Message):
    admin_id = os.getenv("ADMIN_CHAT_ID")
    if not admin_id or str(message.chat.id) != admin_id.strip():
        await message.answer("Команда доступна только администратору.")
        return
    reviews = storage.list_reviews(limit=20)
    if not reviews:
        await message.answer("Пока отзывов нет.")
        return
    for review_id, chat_id, username, display_name, body, created_at, is_read in reviews:
        identity = "@" + username if username else (display_name or str(chat_id))
        status_label = "прочитан" if is_read else "новый"
        await message.answer(f"Отзыв №{review_id} · {status_label}\nОт: {identity} (ID {chat_id})\nДата: {created_at}\n\n{body}")
        if not is_read:
            storage.mark_review_read(review_id)
@dp.message(Command("cancel"))
async def cancel_feedback(message: Message):
    lang = storage.get_language(message.chat.id)
    storage.set_feedback_pending(message.chat.id, False)
    await message.answer(text(lang,"feedback_cancel"))

@dp.callback_query(F.data == "menu")
async def menu(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    storage.set_feedback_pending(chat_id, False)
    lang = storage.get_language(chat_id)
    await safe_edit(callback.message, text(lang,"choose"), main_menu(lang, storage.is_subscribed(chat_id)))
    await callback.answer()

@dp.callback_query(F.data == "address")
async def address(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, f"{text(lang,'address')}: {ADDRESS[lang]}", url_keyboard([('🗺 Как добраться', MAP_URL)], lang))
    await callback.answer()

@dp.callback_query(F.data == "hours")
async def hours(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, department_hours_text(lang,"main"), back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "phone")
async def phone(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, PHONE, back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "website")
async def website(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, text(lang,"website_msg"), url_keyboard([("grodnolib.by",WEBSITE)],lang))
    await callback.answer()

@dp.callback_query(F.data == "map")
async def map_link(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, f"{text(lang,'address')}: {ADDRESS[lang]}", url_keyboard([("Яндекс.Карты",MAP_URL)],lang))
    await callback.answer()

@dp.callback_query(F.data == "status")
async def status(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    key = "status_open" if is_open_now(datetime.now(LIBRARY_TZ),"main") else "status_closed"
    await safe_edit(callback.message, text(lang,key), back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "quote")
async def quote(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, random_quote(lang), back_keyboard(lang))
    await callback.answer()

def genres_keyboard(lang):
    builder = InlineKeyboardBuilder()
    for genre in GENRES:
        builder.button(text=genre_label(genre, lang), callback_data=f"bookgenre:{genre}")
    builder.button(text=text(lang, "book_random"), callback_data="bookrandom")
    builder.button(text=text(lang, "back"), callback_data="menu")
    builder.adjust(1)
    return builder.as_markup()


def genre_books_keyboard(genre, lang):
    builder = InlineKeyboardBuilder()
    for index, book in enumerate(BOOKS):
        if book.get("genre") == genre:
            builder.button(text=f"{book['title']} — {book['author']}", callback_data=f"bookitem:{index}")
    builder.button(text=text(lang, "book_back_genres"), callback_data="books")
    builder.button(text=text(lang, "back"), callback_data="menu")
    builder.adjust(1)
    return builder.as_markup()


def book_detail_keyboard(book, lang):
    builder = InlineKeyboardBuilder()
    builder.button(text=text(lang, "book_back_genres"), callback_data=f"bookgenre:{book['genre']}")
    builder.button(text=text(lang, "book_random"), callback_data="bookrandom")
    builder.button(text=text(lang, "back"), callback_data="menu")
    builder.adjust(1)
    return builder.as_markup()


@dp.callback_query(F.data == "books")
async def book_catalog(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message, text(lang, "books_intro"), genres_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data.startswith("bookgenre:"))
async def book_genre(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    genre = callback.data.split(":", 1)[1]
    selected = books_by_genre(genre)
    if not selected:
        await callback.answer()
        return
    await safe_edit(callback.message, genre_label(genre, lang), genre_books_keyboard(genre, lang))
    await callback.answer()


@dp.callback_query(F.data.startswith("bookitem:"))
async def book_item(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    try:
        index = int(callback.data.split(":", 1)[1])
        book = BOOKS[index]
    except (ValueError, IndexError):
        await callback.answer()
        return
    await safe_edit(callback.message, format_book(book, lang), book_detail_keyboard(book, lang))
    await callback.answer()


@dp.callback_query(F.data == "bookrandom")
async def random_book_callback(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    book = random_book()
    await safe_edit(callback.message, format_book(book, lang), book_detail_keyboard(book, lang))
    await callback.answer()

@dp.callback_query(F.data == "catalog")
async def catalog(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    rows = [(text(lang,key),url) for key,url in RESOURCE_URLS.items()]
    await safe_edit(callback.message, text(lang,"catalog_intro"), url_keyboard(rows,lang))
    await callback.answer()

@dp.callback_query(F.data == "updates")
async def updates_menu(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    builder = InlineKeyboardBuilder()
    builder.button(text=text(lang,"news"),callback_data="updates:news")
    builder.button(text=text(lang,"events"),callback_data="updates:events")
    builder.button(text=text(lang,"back"),callback_data="menu")
    builder.adjust(1)
    await safe_edit(callback.message,text(lang,"updates_intro"),builder.as_markup())
    await callback.answer()

def subscriptions_keyboard(lang, chat_id):
    builder = InlineKeyboardBuilder()
    quote_active = storage.is_subscribed(chat_id)
    builder.button(
        text=text(lang, "unsubscribe" if quote_active else "subscribe"),
        callback_data="subscription:quotes",
    )
    for kind, key in (("news", "news"), ("events", "events")):
        active = storage.is_update_subscribed(chat_id, kind)
        label = text(lang, "subscription_on" if active else "subscription_off").format(
            name=text(lang, key)
        )
        builder.button(text=label, callback_data=f"subscription:{kind}")
    builder.button(text=text(lang, "back"), callback_data="menu")
    builder.adjust(1)
    return builder.as_markup()


@dp.callback_query(F.data == "subscriptions")
async def subscriptions_menu(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    lang = storage.get_language(chat_id)
    await safe_edit(
        callback.message,
        text(lang, "subscriptions_intro"),
        subscriptions_keyboard(lang, chat_id),
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("subscription:"))
async def toggle_update_subscription(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    lang = storage.get_language(chat_id)
    kind = callback.data.split(":", 1)[1]
    if kind not in ("quotes", "news", "events"):
        await callback.answer()
        return

    if kind == "quotes":
        enabled = storage.is_subscribed(chat_id)
        storage.set_subscribed(chat_id, not enabled)
        response = text(lang, "unsubscribed" if enabled else "subscribed")
    else:
        enabled = storage.is_update_subscribed(chat_id, kind)
        if enabled:
            storage.set_update_subscription(chat_id, kind, False)
            response = text(lang, "subscription_disabled").format(name=text(lang, kind))
        else:
            items = await get_updates(kind)
            if not items:
                await callback.answer(text(lang, "subscription_unavailable"), show_alert=True)
                return
            # Establish a baseline: never send old posts when a user first subscribes.
            storage.set_update_subscription(chat_id, kind, True, items[0]["url"])
            response = text(lang, "subscription_enabled").format(name=text(lang, kind))

    await safe_edit(
        callback.message,
        response,
        subscriptions_keyboard(lang, chat_id),
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("updates:"))
async def updates_list(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    kind = callback.data.split(":",1)[1]
    if kind not in ("news","events"):
        await callback.answer()
        return
    items = await get_updates(kind)
    title = text(lang,"news" if kind=="news" else "events")
    fallback_url = NEWS_URL if kind=="news" else EVENTS_URL
    if items:
        lines = [title,""]
        for item in items[:7]:
            lines.append(f"• <a href=\"{_html(item['url'])}\">{_html(item['title'])}</a>")
        body = "\n".join(lines)
    else:
        body = f"{title}\n\n{text(lang,'updates_empty')}"
    await safe_edit(
        callback.message,
        body,
        url_keyboard([(text(lang,"open_news" if kind=="news" else "open_events"),fallback_url)],lang),
        parse_mode="HTML",
    )
    await callback.answer()

def _html(value):
    import html
    return html.escape(value,quote=True)

@dp.callback_query(F.data == "schedule")
async def schedule_menu(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    builder = InlineKeyboardBuilder()
    for key in DEPARTMENT_KEYS:
        builder.button(text=text(lang,f"schedule_{key}"),callback_data=f"schedule:{key}")
    builder.button(text=text(lang,"back"),callback_data="menu")
    builder.adjust(1)
    await safe_edit(callback.message,text(lang,"schedule_intro"),builder.as_markup())
    await callback.answer()

@dp.callback_query(F.data.startswith("schedule:"))
async def schedule_detail(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    key = callback.data.split(":",1)[1]
    if key not in DEPARTMENTS:
        await callback.answer()
        return
    now = datetime.now(LIBRARY_TZ)
    body = department_hours_text(lang,key)
    if is_open_now(now,key):
        body += "\n\n🟢 Сейчас открыто."
    else:
        body += "\n\n🔴 Сейчас закрыто."
    await safe_edit(callback.message,body,back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "faq")
async def faq(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    rows = [(text(lang,"faq_rules"),RULES_URL),(text(lang,"faq_ask"),ASK_LIBRARIAN_URL)]
    await safe_edit(callback.message,text(lang,"faq_intro")+"\n\n"+text(lang,"faq_text"),url_keyboard(rows,lang))
    await callback.answer()

@dp.callback_query(F.data == "feedback")
async def feedback(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    admin_id = os.getenv("ADMIN_CHAT_ID")
    if not admin_id:
        await safe_edit(callback.message,text(lang,"feedback_unavailable"),url_keyboard([(text(lang,"faq_ask"),ASK_LIBRARIAN_URL)],lang))
    else:
        storage.set_feedback_pending(callback.message.chat.id,True)
        await safe_edit(callback.message,text(lang,"feedback_prompt"),back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "review")
async def review_prompt(callback: CallbackQuery):
    lang = storage.get_language(callback.message.chat.id)
    storage.set_feedback_pending(callback.message.chat.id, True, mode="review")
    await safe_edit(callback.message, text(lang,"review_prompt"), back_keyboard(lang))
    await callback.answer()
@dp.message(F.text)
async def receive_feedback(message: Message):
    chat_id = message.chat.id
    if not storage.is_feedback_pending(chat_id):
        return
    lang = storage.get_language(chat_id)
    admin_id = os.getenv("ADMIN_CHAT_ID")
    if not admin_id:
        storage.set_feedback_pending(chat_id,False)
        await message.answer(text(lang,"feedback_unavailable"),reply_markup=url_keyboard([(text(lang,"faq_ask"),ASK_LIBRARIAN_URL)],lang))
        return
    sender = message.from_user
    if storage.get_feedback_mode(chat_id) == "review":
        review_id = storage.add_review(chat_id, sender.username if sender else None, sender.full_name if sender else None, message.text)
        storage.set_feedback_pending(chat_id, False)
        await message.answer(text(lang,"review_saved"))
        if admin_id:
            identity = "@" + sender.username if sender and sender.username else (sender.full_name if sender else str(chat_id))
            try:
                await bot.send_message(int(admin_id), f"Новый отзыв №{review_id}\nОт: {identity}\nID: {chat_id}\n\n{message.text}\n\nИстория: /feedbacks")
            except (ValueError, TelegramForbiddenError, TelegramBadRequest):
                LOG.exception("Review %s was saved but admin notification failed", review_id)
        return
    identity = f"@{sender.username}" if sender and sender.username else f"user_id={sender.id if sender else chat_id}"
    try:
        await bot.send_message(int(admin_id),f"Новое обращение библиотеке\nОт: {identity}\nChat ID: {chat_id}\n\n{message.text}")
    except (ValueError, TelegramForbiddenError, TelegramBadRequest):
        LOG.exception("Could not forward feedback")
        await message.answer(text(lang,"feedback_unavailable"),reply_markup=url_keyboard([(text(lang,"faq_ask"),ASK_LIBRARIAN_URL)],lang))
    else:
        await message.answer(text(lang,"feedback_sent"))
    finally:
        storage.set_feedback_pending(chat_id,False)

@dp.callback_query(F.data == "subscribe")
async def subscribe(callback: CallbackQuery):
    chat_id=callback.message.chat.id
    storage.set_subscribed(chat_id,True)
    lang=storage.get_language(chat_id)
    await safe_edit(callback.message,text(lang,"subscribed"),back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "unsubscribe")
async def unsubscribe(callback: CallbackQuery):
    chat_id=callback.message.chat.id
    storage.set_subscribed(chat_id,False)
    lang=storage.get_language(chat_id)
    await safe_edit(callback.message,text(lang,"unsubscribed"),back_keyboard(lang))
    await callback.answer()

@dp.callback_query(F.data == "language")
async def language(callback: CallbackQuery):
    lang=storage.get_language(callback.message.chat.id)
    await safe_edit(callback.message,text(lang,"language"),language_keyboard())
    await callback.answer()

@dp.callback_query(F.data.startswith("lang:"))
async def pick_language(callback: CallbackQuery):
    chat_id=callback.message.chat.id
    lang=callback.data.split(":",1)[1]
    if lang not in LANGUAGE_NAMES:
        await callback.answer("Unsupported language",show_alert=True)
        return
    storage.set_language(chat_id,lang)
    await safe_edit(callback.message,text(lang,"language_changed"),main_menu(lang,storage.is_subscribed(chat_id)))
    await callback.answer()

async def send_daily_quotes():
    for chat_id,lang in storage.subscribers():
        try:
            compliment = random.choice(COMPLIMENTS.get(lang) or COMPLIMENTS["ru"])
            life_quote = random.choice(LIFE_QUOTES.get(lang) or LIFE_QUOTES["ru"])
            await bot.send_message(chat_id,f"{text(lang,'daily_quote')}\n\n💛 {compliment}\n\n📖 {life_quote}")
        except TelegramForbiddenError:
            LOG.info("Removing blocked subscriber %s",chat_id)
            storage.set_subscribed(chat_id,False)
        except Exception:
            LOG.exception("Failed to send daily quote to %s",chat_id)

async def send_update_notifications():
    for kind in ("news", "events"):
        subscribers = storage.update_subscribers(kind)
        if not subscribers:
            continue
        items = await get_updates(kind)
        if not items:
            continue

        for chat_id, lang, last_url in subscribers:
            if not last_url:
                storage.set_last_update_url(chat_id, kind, items[0]["url"])
                continue
            new_items = []
            marker_found = False
            for item in items:
                if item["url"] == last_url:
                    marker_found = True
                    break
                new_items.append(item)
            if not marker_found:
                # The feed exposes only its latest eight entries; do not flood a
                # subscriber with old posts if their cursor has fallen out.
                LOG.warning("Update cursor for %s is outside the latest feed for chat %s", kind, chat_id)
                storage.set_last_update_url(chat_id, kind, items[0]["url"])
                continue

            if not new_items:
                continue

            label = text(lang, "news" if kind == "news" else "events")
            for item in reversed(new_items):
                try:
                    await bot.send_message(
                        chat_id,
                        f"{label}\n\n{item['title']}\n{item['url']}",
                        disable_web_page_preview=True,
                    )
                    # Advance after each successful send, so a later failure
                    # does not cause already delivered posts to be repeated.
                    storage.set_last_update_url(chat_id, kind, item["url"])
                except TelegramForbiddenError:
                    LOG.info("Removing blocked %s subscriber %s", kind, chat_id)
                    storage.remove_update_subscriber(chat_id, kind)
                    break
                except Exception:
                    LOG.exception("Failed to send %s update to %s", kind, chat_id)
                    break

async def main():
    scheduler=AsyncIOScheduler(timezone=LIBRARY_TZ)
    scheduler.add_job(send_daily_quotes,CronTrigger(hour=int(os.getenv("QUOTE_HOUR","9")),minute=int(os.getenv("QUOTE_MINUTE","0"))))
    interval = max(5, int(os.getenv("UPDATES_INTERVAL_MINUTES", "30")))
    scheduler.add_job(send_update_notifications, IntervalTrigger(minutes=interval))
    scheduler.start()
    LOG.info("Bot started; daily quotes at %s:%s; news/events every %s minutes",os.getenv("QUOTE_HOUR","9"),os.getenv("QUOTE_MINUTE","0"),interval)
    try:
        await dp.start_polling(bot)
    finally:
        scheduler.shutdown(wait=False)
        storage.close()
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
