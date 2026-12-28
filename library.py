from datetime import datetime
from zoneinfo import ZoneInfo

LIBRARY_TZ = ZoneInfo("Europe/Minsk")

LIBRARY_NAME = {
    "be": "Гродзенская абласная навуковая бібліятэка імя Я. Ф. Карскага",
    "ru": "Гродненская областная научная библиотека имени Я. Ф. Карского",
    "en": "Y. F. Karski Grodno Regional Scientific Library",
    "uk": "Гродненська обласна наукова бібліотека імені Я. Ф. Карського",
    "pl": "Grodzieńska Obwodowa Biblioteka Naukowa im. J.F. Karskiego",
}

ADDRESS = {
    "be": "вул. Карбышава 17, Гродна, Гродзенская вобласць",
    "ru": "ул. Карбышева 17, Гродно, Гродненская область",
    "en": "17 Karbysheva St., Grodno, Grodno Region",
    "uk": "вул. Карбишева 17, Гродно, Гродненська область",
    "pl": "ul. Karbyszewa 17, Grodno, obwód grodzieński",
}

PHONE = "8 0152 71-89-46"

WEBSITE = "https://grodnolib.by/"

MAP_URL = "https://yandex.by/maps/?text=%D1%83%D0%BB.%20%D0%9A%D0%B0%D1%80%D0%B1%D1%8B%D1%88%D0%B5%D0%B2%D0%B0%2017%2C%20%D0%93%D1%80%D0%BE%D0%B4%D0%BD%D0%BE"

SCHEDULE = {
    0: ("10:00", "19:00"),
    1: ("10:00", "19:00"),
    2: ("10:00", "19:00"),
    3: ("10:00", "19:00"),
    4: None,
    5: ("10:00", "18:00"),
    6: ("10:00", "18:00"),
}

DAYS = {
    "be": ["Панядзелак", "Аўторак", "Сяреда", "Чацвер", "Пятніца", "Субота", "Нядзеля"],
    "ru": ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"],
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "uk": ["Понеділок", "Вівторок", "Середа", "Четвер", "П’ятниця", "Субота", "Неділя"],
    "pl": ["Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela"],
}

CLOSED_WORD = {"be": "зачынена", "ru": "закрыто", "en": "Closed", "uk": "закрито", "pl": "zamknięte"}


def is_open_now(now: datetime) -> bool:
    if now.tzinfo is None:
        now = now.replace(tzinfo=LIBRARY_TZ)
    else:
        now = now.astimezone(LIBRARY_TZ)
    today = SCHEDULE[now.weekday()]
    if today is None:
        return False
    opening = datetime.strptime(today[0], "%H:%M").time()
    closing = datetime.strptime(today[1], "%H:%M").time()
    return opening <= now.time() < closing


def hours_text(lang: str) -> str:
    lines = []
    for weekday, day_name in enumerate(DAYS[lang]):
        slot = SCHEDULE[weekday]
        if slot is None:
            lines.append(f"{day_name}: {CLOSED_WORD[lang]}")
        else:
            lines.append(f"{day_name}: {slot[0]}—{slot[1]}")
    return "\n".join(lines)
