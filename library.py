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
    lines = [f"{spec['name']}\n{spec['address']}"]
    for weekday, day_name in enumerate(days):
        slot = spec["days"].get(weekday)
        if slot:
            line = f"{day_name}: {slot[0]}—{slot[1]}"
            lunch = spec.get("lunch", {}).get(weekday)
            if lunch:
                line += f" (обед {lunch[0]}—{lunch[1]})"
        else:
            line = f"{day_name}: выходной"
        lines.append(line)
    sanitary = spec.get("sanitary")
    if sanitary:
        weekday, occurrence = sanitary
        lines.append(f"Санитарный день: {occurrence}-й {days[weekday].lower()} месяца.")
    return "\n".join(lines)

def hours_text(lang):
    spec = DEPARTMENTS["main"]
    days = DAYS.get(lang, DAYS["ru"])
    return "\\n".join(
        f"{day}: {spec['days'][weekday][0]}—{spec['days'][weekday][1]}"
        if weekday in spec["days"] else f"{day}: {'закрыто' if lang == 'ru' else 'Closed'}"
        for weekday, day in enumerate(days)
    )
