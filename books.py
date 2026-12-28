import random

BOOKS = [
    {
        "title": "Новая зямля",
        "author": "Яків Колас",
        "description": {
            "be": "Паэма пра працу, зямлю і радасць стварэння.",
            "ru": "Поэма о труде, земле и радости созидания.",
            "en": "A poem about labor, land, and the joy of creation.",
            "uk": "Поема про працю, землю та радість творення.",
            "pl": "Poema o pracy, ziemi i radości tworzenia.",
        },
    },
    {
        "title": "Павлинка",
        "author": "Янка Купала",
        "description": {
            "be": "Лірычная п’еса пра каханне, мроі і жыццё вёскі.",
            "ru": "Лирическая пьеса о любви, мечтах и жизни деревни.",
            "en": "A lyrical play about love, dreams, and village life.",
            "uk": "Лірична п’єса про кохання, мрії та життя села.",
            "pl": "Liryczna sztuka o miłości, marzeniach i życiu wsi.",
        },
    },
    {
        "title": "Война и мир",
        "author": "Лев Толстой",
        "description": {
            "be": "Эпічны раман пра сям’ю, вайну і пошук сэнсу жыцця.",
            "ru": "Эпический роман о семье, войне и поиске смысла жизни.",
            "en": "An epic novel about family, war, and the search for meaning in life.",
            "uk": "Епічний роман про сім’ю, війну та пошук сенсу життя.",
            "pl": "Epicka powieść o rodzinie, wojnie i poszukiwaniu sensu życia.",
        },
    },
    {
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "description": {
            "be": "Псіхалагічны раман пра віну, пакаранне і выкупленне.",
            "ru": "Психологический роман о вине, наказании и искуплении.",
            "en": "A psychological novel about guilt, punishment, and redemption.",
            "uk": "Психологічний роман про вину, покарання та спокуту.",
            "pl": "Powieść psychologiczna o winie, karze i odkupieniu.",
        },
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "description": {
            "be": "Класічная гісторыя пра каханне, гордасць і грамадскія правілы.",
            "ru": "Классическая история о любви, гордости и общественных правилах.",
            "en": "A classic story of love, pride, and social expectations.",
            "uk": "Класична історія про кохання, гордість і суспільні очікування.",
            "pl": "Klasyczna historia o miłości, dumie i oczekiwaniach społecznych.",
        },
    },
    {
        "title": "The Hobbit",
        "author": "J. R. R. Tolkien",
        "description": {
            "be": "Казачная прыгодніцкая гісторыя пра мужнасць і дом.",
            "ru": "Сказочная приключенческая история о мужестве и доме.",
            "en": "A fairy-tale adventure about courage and home.",
            "uk": "Казкова пригодницька історія про мужність і дім.",
            "pl": "Bajkowa przygodowa historia o odwadze i domu.",
        },
    },
    {
        "title": "Захар Беркут",
        "author": "Іван Франко",
        "description": {
            "be": "Гістарычная аповесць пра мужнасць і адзінства людзей.",
            "ru": "Историческая повесть о мужестве и единстве людей.",
            "en": "A historical tale about courage and unity.",
            "uk": "Історична повість про мужність і єдність людей.",
            "pl": "Historyczna opowieść o odwadze i jedności ludzi.",
        },
    },
    {
        "title": "Кайдашева сім'я",
        "author": "Іван Нечуй-Левицький",
        "description": {
            "be": "Камічная сямейная сага пра людскія слабасці.",
            "ru": "Комическая семейная сага о человеческих слабостях.",
            "en": "A comic family saga about human weaknesses.",
            "uk": "Комічна сімейна сага про людські слабкості.",
            "pl": "Komiczna saga rodzinna o ludzkich słabościach.",
        },
    },
]


def random_book() -> dict:
    return random.choice(BOOKS)


def format_book(book: dict, lang: str) -> str:
    description = book["description"].get(lang) or book["description"]["ru"]
    return f"📚 {book['title']}\n✍️ {book['author']}\n\n{description}"
