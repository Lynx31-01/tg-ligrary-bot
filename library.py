from calendar import monthrange
from datetime import datetime
from zoneinfo import ZoneInfo

LIBRARY_TZ = ZoneInfo("Europe/Minsk")
LIBRARY_NAME = {
"be":"Гродзенская абласная навуковая бібліятэка імя Я. Ф. Карскага","ru":"Гродненская областная научная библиотека имени Я. Ф. Карского","en":"Y. F. Karski Grodno Regional Scientific Library","uk":"Гродненська обласна наукова бібліотека імені Я. Ф. Карського","pl":"Grodzieńska Obwodowa Biblioteka Naukowa im. J.F. Karskiego"}
ADDRESS = {"be":"вул. Карбышава 17, Гродна","ru":"ул. Карбышева 17, Гродно","en":"17 Karbysheva St., Grodno","uk":"вул. Карбишева 17, Гродно","pl":"ul. Karbyszewa 17, Grodno"}
PHONE = "+375 (152) 71-89-48; +375 (152) 71-89-45"
DAYS = {
"be":["Панядзелак","Аўторак","Серада","Чацвер","Пятніца","Субота","Нядзеля"],
"ru":["Понедельник","Вторник","Среда","Четверг","Пятница","Суббота","Воскресенье"],
"en":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
"uk":["Понеділок","Вівторок","Середа","Четвер","П’ятниця","Субота","Неділя"],
"pl":["Poniedziałek","Wtorek","Środa","Czwartek","Piątek","Sobota","Niedziela"]}

# weekday keys: 0=Mon ... 6=Sun. None means closed; times are local.
DEPARTMENTS = {
"main": {"days": {0:("10:00","19:00"),1:("10:00","19:00"),2:("10:00","19:00"),3:("10:00","19:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(0,2), "address":"ул. Карбышева, 17", "name":"Отделы обслуживания читателей главного корпуса"},
"fund": {"days": {0:("10:00","18:00"),1:("10:00","18:00"),2:("10:00","18:00"),3:("10:00","18:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(0,2), "address":"ул. Советская, 8", "name":"Сектор хранения основного фонда"},
"art": {"days": {0:("10:00","19:00"),1:("10:00","19:00"),2:("10:00","19:00"),3:("10:00","19:00"),4:("10:00","18:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(1,1), "address":"ул. Советская, 25", "name":"Отдел искусства"},
"child": {"days": {0:("10:00","19:00"),1:("10:00","19:00"),2:("10:00","19:00"),3:("10:00","19:00"),4:("10:00","18:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(1,1), "address":"ул. Советская, 25", "name":"Детский отдел"},
"youth": {"days": {0:("10:00","19:00"),1:("10:00","19:00"),2:("10:00","19:00"),3:("10:00","19:00"),4:("10:00","18:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(1,1), "address":"ул. Ожешко, 17", "name":"Юношеский отдел"},
"foreign": {"days": {0:("10:00","19:00"),1:("10:00","19:00"),2:("10:00","19:00"),3:("10:00","19:00"),4:("10:00","18:00"),5:("10:00","18:00"),6:("10:00","18:00")}, "sanitary":(1,1), "address":"ул. Ожешко, 17", "name":"Отдел изданий на иностранных языках"},
"admin": {"days": {0:("08:30","17:30"),1:("08:30","17:30"),2:("08:30","17:30"),3:("08:30","17:30"),4:("08:30","17:00")}, "lunch":{0:("13:00","14:00"),1:("13:00","14:00"),2:("13:00","14:00"),3:("13:00","14:00"),4:("13:00","13:30")}, "address":"ул. Карбышева, 17", "name":"Администрация и служебные отделы"}
}

DEPARTMENT_NAMES = {
"be": {"main":"Абслугоўванне чытачоў галоўнага корпуса","fund":"Сектар захоўвання асноўнага фонду","art":"Аддзел мастацтва","child":"Дзіцячы аддзел","youth":"Юнацкі аддзел","foreign":"Аддзел замежных выданняў","admin":"Адміністрацыя і службовыя аддзелы"},
"ru": {"main":"Отделы обслуживания читателей главного корпуса","fund":"Сектор хранения основного фонда","art":"Отдел искусства","child":"Детский отдел","youth":"Юношеский отдел","foreign":"Отдел изданий на иностранных языках","admin":"Администрация и служебные отделы"},
"en": {"main":"Main building — reader services","fund":"Main collection storage","art":"Arts department","child":"Children's department","youth":"Youth department","foreign":"Foreign publications department","admin":"Administration and office departments"},
"uk": {"main":"Обслуговування читачів головного корпусу","fund":"Сектор зберігання основного фонду","art":"Відділ мистецтва","child":"Дитячий відділ","youth":"Юнацький відділ","foreign":"Відділ іноземних видань","admin":"Адміністрація та службові відділи"},
"pl": {"main":"Obsługa czytelników — budynek główny","fund":"Magazyn zbiorów głównych","art":"Dział sztuki","child":"Dział dziecięcy","youth":"Dział młodzieżowy","foreign":"Dział zbiorów obcojęzycznych","admin":"Administracja i działy biurowe"},
}
DEPARTMENT_ADDRESSES = {
"main":{"be":"вул. Карбышава, 17","ru":"ул. Карбышева, 17","en":"17 Karbysheva St.","uk":"вул. Карбишева, 17","pl":"ul. Karbyszewa 17"},
"fund":{"be":"вул. Савецкая, 8","ru":"ул. Советская, 8","en":"8 Sovetskaya St.","uk":"вул. Радянська, 8","pl":"ul. Sowiecka 8"},
"art":{"be":"вул. Савецкая, 25","ru":"ул. Советская, 25","en":"25 Sovetskaya St.","uk":"вул. Радянська, 25","pl":"ul. Sowiecka 25"},
"child":{"be":"вул. Савецкая, 25","ru":"ул. Советская, 25","en":"25 Sovetskaya St.","uk":"вул. Радянська, 25","pl":"ul. Sowiecka 25"},
"youth":{"be":"вул. Ажэшкі, 17","ru":"ул. Ожешко, 17","en":"17 Ozheshko St.","uk":"вул. Ожешка, 17","pl":"ul. Ożeszki 17"},
"foreign":{"be":"вул. Ажэшкі, 17","ru":"ул. Ожешко, 17","en":"17 Ozheshko St.","uk":"вул. Ожешка, 17","pl":"ul. Ożeszki 17"},
"admin":{"be":"вул. Карбышава, 17","ru":"ул. Карбышева, 17","en":"17 Karbysheva St.","uk":"вул. Карбишева, 17","pl":"ul. Karbyszewa 17"},
}
CLOSED_LABEL = {"be":"выхадны","ru":"выходной","en":"Closed","uk":"вихідний","pl":"Nieczynne"}
LUNCH_LABEL = {"be":"перапынак","ru":"обед","en":"lunch break","uk":"перерва","pl":"przerwa obiadowa"}
SANITARY_LABEL = {"be":"Санітарны дзень","ru":"Санитарный день","en":"Sanitation day","uk":"Санітарний день","pl":"Dzień sanitarny"}

def nth_weekday(year, month, weekday, occurrence):
    first_weekday = datetime(year, month, 1).weekday()
    day = 1 + (weekday - first_weekday) % 7 + (occurrence - 1) * 7
    return day if day <= monthrange(year, month)[1] else None

def is_sanitary_day(key, now):
    rule = DEPARTMENTS[key].get("sanitary")
    return bool(rule and now.day == nth_weekday(now.year, now.month, rule[0], rule[1]))

def is_open_now(now, department="main"):
    now = now.replace(tzinfo=LIBRARY_TZ) if now.tzinfo is None else now.astimezone(LIBRARY_TZ)
    spec = DEPARTMENTS[department]
    if is_sanitary_day(department, now):
        return False
    slot = spec["days"].get(now.weekday())
    if not slot:
        return False
    current = now.strftime("%H:%M")
    if not (slot[0] <= current < slot[1]):
        return False
    lunch = spec.get("lunch", {}).get(now.weekday())
    return not (lunch and lunch[0] <= current < lunch[1])

def department_hours_text(lang, key):
    spec = DEPARTMENTS[key]
    days = DAYS.get(lang, DAYS["ru"])
    lines = [
        f"{DEPARTMENT_NAMES.get(lang, DEPARTMENT_NAMES['ru'])[key]}\n"
        f"{DEPARTMENT_ADDRESSES[key].get(lang, DEPARTMENT_ADDRESSES[key]['ru'])}"
    ]
    for weekday, day_name in enumerate(days):
        slot = spec["days"].get(weekday)
        if slot:
            line = f"{day_name}: {slot[0]}—{slot[1]}"
            lunch = spec.get("lunch", {}).get(weekday)
            if lunch:
                line += f" ({LUNCH_LABEL.get(lang, LUNCH_LABEL[\"ru\"])} {lunch[0]}—{lunch[1]})"
        else:
            line = f"{day_name}: {CLOSED_LABEL.get(lang, CLOSED_LABEL[\"ru\"])}"
        lines.append(line)
    sanitary = spec.get("sanitary")
    if sanitary:
        weekday, occurrence = sanitary
        if lang == "en":
            ordinal = "1st" if occurrence == 1 else "2nd"
            detail = f"{ordinal} {days[weekday]} of each month"
        elif lang == "pl":
            detail = f"{'Pierwszy' if occurrence == 1 else 'Drugi'} {days[weekday].lower()} miesiąca"
        elif lang == "be":
            detail = f"{'Першы' if occurrence == 1 else 'Другі'} {days[weekday].lower()} месяца"
        elif lang == "uk":
            detail = f"{'Перший' if occurrence == 1 else 'Другий'} {days[weekday].lower()} місяця"
        else:
            detail = f"{occurrence}-й {days[weekday].lower()} месяца"
        lines.append(f"{SANITARY_LABEL.get(lang, SANITARY_LABEL['ru'])}: {detail}.")
    return "\n".join(lines)

def hours_text(lang):
    spec = DEPARTMENTS["main"]
    days = DAYS.get(lang, DAYS["ru"])
    return "\n".join(
        f"{day}: {spec['days'][weekday][0]}—{spec['days'][weekday][1]}"
        if weekday in spec["days"] else f"{day}: {'закрыто' if lang == 'ru' else 'Closed'}"
        for weekday, day in enumerate(days)
    )
