import random

COMPLIMENTS = {
    "be": [
        "У вас цудоўнае ўменне заўважаць цікавае ў звычайным. ✨",
        "Ваша цікаўнасць — сапраўдная суперсіла. 📚",
        "Вы мацнейшыя, чым часам самі пра сябе думаеце.",
        "Вашы маленькія крокі таксама вартыя пахвалы.",
        "Дзякуй, што захоўваеце ў сабе дабрыню і цікаўнасць.",
        "У вас ёсць права ганарыцца тым, чаго ўжо дасягнулі.",
        "Свет становіцца багацейшым дзякуючы людзям, якія не перастаюць вучыцца. Гэта пра вас!",
        "Вы не абавязаны быць ідэальнымі, каб быць цудоўнымі.",
        "Няхай сёння вы ўбачыце ў сабе хаця б адну нагоду для гонару.",
        "Ваша імкненне да новага заслугоўвае павагі."
    ],
    "ru": [
        "У вас замечательное умение замечать интересное в обычных вещах. ✨",
        "Ваше любопытство — настоящая суперсила. 📚",
        "Вы сильнее, чем иногда сами о себе думаете.",
        "Ваши маленькие шаги тоже заслуживают похвалы.",
        "Спасибо, что сохраняете в себе доброту и интерес к миру.",
        "У вас есть полное право гордиться тем, чего вы уже достигли.",
        "Миру нужны люди, которые не перестают учиться. И вы один из них!",
        "Вам не нужно быть идеальным человеком, чтобы быть замечательным.",
        "Пусть сегодня вы найдёте в себе хотя бы один повод для гордости.",
        "Ваше стремление узнавать новое достойно уважения."
    ],
    "en": [
        "You have a gift for finding something interesting in ordinary things. ✨",
        "Your curiosity is a real superpower. 📚",
        "You are stronger than you sometimes give yourself credit for.",
        "Your small steps deserve recognition too.",
        "Thank you for keeping your kindness and curiosity alive.",
        "You have every reason to be proud of how far you have come.",
        "The world needs people who never stop learning — people like you!",
        "You do not have to be perfect to be wonderful.",
        "May you find at least one reason to be proud of yourself today.",
        "Your willingness to discover something new deserves respect."
    ],
    "uk": [
        "У вас чудове вміння помічати цікаве у звичайних речах. ✨",
        "Ваша допитливість — справжня суперсила. 📚",
        "Ви сильніші, ніж іноді самі про себе думаєте.",
        "Ваші маленькі кроки теж заслуговують на похвалу.",
        "Дякуємо, що зберігаєте в собі доброту й цікавість до світу.",
        "Ви маєте повне право пишатися тим, чого вже досягли.",
        "Світу потрібні люди, які не припиняють навчатися. І ви — одна з них!",
        "Не потрібно бути ідеальними, щоб бути чудовими.",
        "Нехай сьогодні ви знайдете в собі хоча б одну причину для гордості.",
        "Ваше прагнення пізнавати нове варте поваги."
    ],
    "pl": [
        "Masz niezwykły dar dostrzegania ciekawych rzeczy w codzienności. ✨",
        "Twoja ciekawość to prawdziwa supermoc. 📚",
        "Jesteś silniejszy, niż czasem sam o sobie myślisz.",
        "Twoje małe kroki także zasługują na uznanie.",
        "Dziękujemy, że zachowujesz w sobie życzliwość i ciekawość świata.",
        "Masz prawo być dumny z tego, co już osiągnąłeś.",
        "Świat potrzebuje ludzi, którzy nie przestają się uczyć — takich jak Ty!",
        "Nie musisz być idealny, żeby być wspaniałym człowiekiem.",
        "Obyś znalazł dziś choć jeden powód do dumy z siebie.",
        "Twoja chęć poznawania nowych rzeczy zasługuje na szacunek."
    ]
}

LIFE_QUOTES = {
    "be": [
        "Не кожная старонка жыцця павінна быць яркай — часам важна проста працягваць чытаць.",
        "Вялікія змены часта пачынаюцца з маленькага рашэння.",
        "Не параўноўвайце свой шлях з чужой гісторыяй: у кожнай кнігі свой сюжэт.",
        "Памылка — не канец гісторыі, а магчымасць перапісаць наступны раздзел.",
        "Час, укладзены ў веды, ніколі не бывае змарнаваным.",
        "Часам адпачынак — гэта таксама важны крок наперад.",
        "Сапраўдная мудрасць пачынаецца з гатоўнасці задаваць пытанні.",
        "Беражыце людзей, побач з якімі можна быць сабой.",
        "Не ўсё трэба вырашыць сёння. Некаторым адказам патрэбны час.",
        "Кожная прачытаная кніга — гэта яшчэ адно акно ў чужы свет."
    ],
    "ru": [
        "Не каждая страница жизни должна быть яркой — иногда важно просто продолжать читать.",
        "Большие перемены часто начинаются с одного небольшого решения.",
        "Не сравнивайте свой путь с чужой историей: у каждой книги свой сюжет.",
        "Ошибка — не конец истории, а возможность переписать следующую главу.",
        "Время, вложенное в знания, никогда не потрачено зря.",
        "Иногда отдых — это тоже важный шаг вперёд.",
        "Настоящая мудрость начинается с готовности задавать вопросы.",
        "Берегите людей, рядом с которыми можно быть собой.",
        "Не всё нужно решить сегодня. Некоторым ответам требуется время.",
        "Каждая прочитанная книга — ещё одно окно в чужой мир."
    ],
    "en": [
        "Not every page of life has to be bright; sometimes it is enough to keep reading.",
        "Great changes often begin with one small decision.",
        "Do not compare your path with someone else's story: every book has its own plot.",
        "A mistake is not the end of the story, but a chance to rewrite the next chapter.",
        "Time invested in learning is never wasted.",
        "Sometimes rest is an important step forward, too.",
        "Wisdom begins with the willingness to ask questions.",
        "Treasure the people around whom you can be yourself.",
        "Not everything has to be solved today. Some answers need time.",
        "Every book you read is another window into someone else's world."
    ],
    "uk": [
        "Не кожна сторінка життя має бути яскравою — іноді важливо просто продовжувати читати.",
        "Великі зміни часто починаються з одного невеликого рішення.",
        "Не порівнюйте свій шлях із чужою історією: у кожної книжки свій сюжет.",
        "Помилка — не кінець історії, а можливість переписати наступний розділ.",
        "Час, вкладений у знання, ніколи не витрачений марно.",
        "Іноді відпочинок — це теж важливий крок уперед.",
        "Справжня мудрість починається з готовності ставити запитання.",
        "Бережіть людей, поруч із якими можна бути собою.",
        "Не все потрібно вирішити сьогодні. Деяким відповідям потрібен час.",
        "Кожна прочитана книжка — ще одне вікно в чужий світ."
    ],
    "pl": [
        "Nie każda strona życia musi być jasna — czasem wystarczy po prostu czytać dalej.",
        "Wielkie zmiany często zaczynają się od jednej małej decyzji.",
        "Nie porównuj swojej drogi z cudzą historią: każda książka ma własną fabułę.",
        "Błąd nie jest końcem historii, lecz szansą na napisanie kolejnego rozdziału.",
        "Czas poświęcony na naukę nigdy nie jest stracony.",
        "Czasami odpoczynek także jest ważnym krokiem naprzód.",
        "Prawdziwa mądrość zaczyna się od gotowości zadawania pytań.",
        "Dbaj o ludzi, przy których możesz być sobą.",
        "Nie wszystko trzeba rozwiązać dzisiaj. Niektóre odpowiedzi potrzebują czasu.",
        "Każda przeczytana książka to kolejne okno na cudzy świat."
    ]
}

# Объединённый список используется для ручной команды /quote.
QUOTES = {lang: COMPLIMENTS[lang] + LIFE_QUOTES[lang] for lang in COMPLIMENTS}
