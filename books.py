import random

BOOKS = [
    {
        "title": "Новая зямля",
        "author": "Якуб Колас",
        "genre": "belarusian",
        "description": {
            "be": "Паэма пра працу, зямлю, сямейныя каштоўнасці і імкненне чалавека да лепшай долі.",
            "ru": "Поэма о труде, земле, семейных ценностях и стремлении человека к лучшей доле.",
            "en": "A poem about work, land, family values, and the human longing for a better life.",
            "uk": "Поема про працю, землю, родинні цінності та прагнення людини до кращої долі.",
            "pl": "Poemat o pracy, ziemi, wartościach rodzinnych i ludzkim dążeniu do lepszego życia."
        }
    },
    {
        "title": "Павлинка",
        "author": "Янка Купала",
        "genre": "belarusian",
        "description": {
            "be": "Лірычная камедыя пра маладую дзяўчыну, якая хоча сама выбіраць каханне і свой жыццёвы шлях. Праз гумар і вясковыя звычаі п’еса гаворыць пра свабоду асобы, канфлікт пакаленняў і права чалавека на ўласны голас.",
            "ru": "Лирическая комедия о молодой девушке, которая хочет сама выбирать любовь и жизненный путь. Через юмор и деревенские нравы пьеса говорит о свободе личности, конфликте поколений и праве человека распоряжаться собственной судьбой.",
            "en": "A lyrical comedy about a young woman determined to choose her own love and future. Through humor and village customs, the play explores personal freedom, generational conflict, and the right to shape one's own life.",
            "uk": "Лірична комедія про молоду дівчину, яка прагне сама обирати кохання та життєвий шлях. Через гумор і сільські звичаї п’єса розповідає про свободу особистості, конфлікт поколінь і право людини на власну долю.",
            "pl": "Liryczna komedia o młodej dziewczynie, która chce sama wybrać miłość i własną drogę. Poprzez humor i wiejskie obyczaje utwór porusza temat wolności jednostki, konfliktu pokoleń i prawa do decydowania o sobie."
        }
    },
    {
        "title": "Война и мир",
        "author": "Лев Толстой",
        "genre": "classics",
        "description": {
            "be": "Маштабная эпапея пра жыццё некалькіх сем’яў на фоне напалеонаўскіх войнаў і падзей 1812 года. Асабістыя гісторыі П’ера Безухава, Андрэя Балконскага і Наташы Растовай пераплятаюцца з лёсам краіны. Раман даследуе каханне, сям’ю, маральны выбар, гістарычную памяць і тое, як чалавек шукае сэнс у свеце, які пастаянна змяняецца.",
            "ru": "Масштабная эпопея о жизни нескольких семей на фоне наполеоновских войн и событий 1812 года. Личные истории Пьера Безухова, Андрея Болконского и Наташи Ростовой переплетаются с судьбой страны. Роман исследует любовь, семью, нравственный выбор, историческую память и то, как человек ищет смысл в мире, который постоянно меняется.",
            "en": "An expansive epic following several families during the Napoleonic Wars and the 1812 invasion of Russia. The lives of Pierre Bezukhov, Andrei Bolkonsky, and Natasha Rostova intertwine with the fate of a nation. The novel explores love, family, moral choice, historical memory, and the search for meaning amid upheaval.",
            "uk": "Масштабна епопея про життя кількох родин на тлі наполеонівських війн і подій 1812 року. Особисті історії П’єра Безухова, Андрія Болконського та Наташі Ростової переплітаються з долею країни. Роман досліджує кохання, родину, моральний вибір, історичну пам’ять і пошук сенсу у світі, що постійно змінюється.",
            "pl": "Rozległa epopeja o losach kilku rodzin na tle wojen napoleońskich i wydarzeń 1812 roku. Historie Pierre’a Bezuchowa, Andrzeja Bołkońskiego i Nataszy Rostowej splatają się z dziejami kraju. Powieść podejmuje tematy miłości, rodziny, wyborów moralnych, pamięci historycznej i poszukiwania sensu w zmieniającym się świecie."
        }
    },
    {
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "genre": "psychological",
        "description": {
            "be": "Псіхалагічны раман пра студэнта Радзівона Раскольнікава, які спрабуе апраўдаць злачынства тэорыяй пра «незвычайных» людзей. Але пасля зробленага яго пераследуюць страх, віна і ўнутраны разлад. Гэта гісторыя пра сумленне, спагаду, маральную адказнасць і магчымасць духоўнага адраджэння.",
            "ru": "Психологический роман о студенте Родионе Раскольникове, который пытается оправдать преступление теорией о «необыкновенных» людях. Но после содеянного его преследуют страх, вина и внутренний разлад. Это история о совести, сострадании, нравственной ответственности и возможности духовного возрождения.",
            "en": "A psychological novel about student Rodion Raskolnikov, who tries to justify a crime through his theory of extraordinary people. Guilt, fear, and inner turmoil soon undermine his certainty. The story examines conscience, compassion, moral responsibility, and the possibility of spiritual renewal.",
            "uk": "Психологічний роман про студента Родіона Раскольникова, який намагається виправдати злочин теорією про «незвичайних» людей. Та після скоєного його переслідують страх, провина й душевний розлад. Це історія про совість, співчуття, моральну відповідальність і можливість духовного відродження.",
            "pl": "Powieść psychologiczna o studencie Rodionie Raskolnikowie, który próbuje usprawiedliwić zbrodnię teorią o ludziach „niezwykłych”. Po dokonaniu czynu dręczą go jednak strach, poczucie winy i wewnętrzny rozpad. To opowieść o sumieniu, współczuciu, odpowiedzialności moralnej i możliwości odrodzenia."
        }
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "genre": "classics",
        "description": {
            "be": "Раман пра Элізабэт Бэнэт і містэра Дарсі, чые першыя ўражанні адно пра аднаго аказваюцца памылковымі. На фоне англійскага правінцыйнага грамадства аўтарка з тонкай іроніяй паказвае залежнасць жанчын ад шлюбу, класавыя забабоны і сілу асабістай годнасці. Гэта гісторыя пра тое, як шчырасць і самапазнанне дапамагаюць пераадолець ганарлівасць і прадузятасць.",
            "ru": "Роман об Элизабет Беннет и мистере Дарси, чьи первые впечатления друг о друге оказываются ошибочными. На фоне английского провинциального общества автор с тонкой иронией показывает зависимость женщин от брака, классовые предрассудки и силу личного достоинства. Это история о том, как искренность и самопознание помогают преодолеть гордость и предубеждение.",
            "en": "Elizabeth Bennet and Mr Darcy misjudge one another after their first encounters. With wit and social insight, Austen examines marriage, class prejudice, women's limited choices, and personal dignity in provincial England. It is a story about how honesty and self-knowledge can challenge pride and first impressions.",
            "uk": "Роман про Елізабет Беннет і містера Дарсі, чиї перші враження одне про одного виявляються хибними. З тонкою іронією авторка змальовує шлюбні очікування, станові упередження та гідність особистості в англійському провінційному суспільстві. Це історія про те, як щирість і самопізнання допомагають подолати гордість і упередження.",
            "pl": "Powieść o Elizabeth Bennet i panu Darcym, których pierwsze oceny okazują się mylne. Austen z ironią ukazuje małżeństwo, uprzedzenia klasowe, ograniczone możliwości kobiet i znaczenie godności w angielskim społeczeństwie prowincjonalnym. To historia o tym, jak szczerość i samopoznanie pomagają przezwyciężyć dumę i przesądy."
        }
    },
    {
        "title": "The Hobbit",
        "author": "J. R. R. Tolkien",
        "genre": "fantasy",
        "description": {
            "be": "Більба Бэгінса, які любіць спакой і ўтульнасць, нечакана ўцягваюць у падарожжа з гномамі, што хочуць вярнуць скарб, захоплены цмокам Смаўгам. Прыгода выпрабоўвае яго кемлівасць і адвагу, а сустрэчы з рознымі істотамі адкрываюць у героі якасці, пра якія ён сам не ведаў. Казачная гісторыя пра сяброўства, смеласць і нечаканае сталенне.",
            "ru": "Бильбо Бэггинса, который любит покой и уют, неожиданно втягивают в путешествие с гномами, желающими вернуть сокровища, захваченные драконом Смаугом. Приключение проверяет его смекалку и храбрость, а встречи с разными существами открывают в герое качества, о которых он сам не подозревал. Сказочная история о дружбе, смелости и неожиданном взрослении.",
            "en": "Bilbo Baggins, a comfort-loving hobbit, is drawn into a journey with dwarves seeking to reclaim treasure guarded by the dragon Smaug. The adventure tests his wit and courage, revealing strengths he never knew he possessed. A warm fantasy about friendship, bravery, and unexpected personal growth.",
            "uk": "Більбо Торбин, який цінує спокій і затишок, несподівано вирушає в мандрівку з гномами, що прагнуть повернути скарби, захоплені драконом Смоґом. Пригода випробовує його кмітливість і відвагу та відкриває риси, про які він сам не здогадувався. Казкова історія про дружбу, сміливість і дорослішання.",
            "pl": "Bilbo Baggins, hobbit ceniący spokój i wygodę, wyrusza niespodziewanie z krasnoludami, by odzyskać skarb strzeżony przez smoka Smauga. Wyprawa wystawia na próbę jego spryt i odwagę, ujawniając cechy, których sam się nie spodziewał. Ciepła opowieść fantasy o przyjaźni, śmiałości i dojrzewaniu."
        }
    },
    {
        "title": "Захар Беркут",
        "author": "Іван Франко",
        "genre": "belarusian",
        "description": {
            "be": "Гістарычная аповесць пераносіць у Карпаты XIII стагоддзя, дзе горная абшчына рыхтуецца абараняць сваю зямлю ад мангольскага нашэсця. У цэнтры — мудры Захар Беркут, яго сын Максім і супольнасць, якая ставіць агульную свабоду вышэй за асабістую выгаду. Твор разважае пра салідарнасць, адказнасць, вернасць і сілу людзей, здольных дзейнічаць разам.",
            "ru": "Историческая повесть переносит в Карпаты XIII века, где горная община готовится защищать свою землю от монгольского нашествия. В центре — мудрый Захар Беркут, его сын Максим и сообщество, ставящее общую свободу выше личной выгоды. Произведение размышляет о солидарности, ответственности, верности и силе людей, способных действовать сообща.",
            "en": "Set in the Carpathians of the thirteenth century, this historical tale follows a mountain community preparing to defend its home from a Mongol invasion. Elder Zakhar Berkut, his son Maksym, and their neighbors place collective freedom above personal gain. The story celebrates solidarity, responsibility, loyalty, and the strength of people acting together.",
            "uk": "Історична повість переносить у Карпати XIII століття, де гірська громада готується захищати свою землю від монгольської навали. У центрі — мудрий Захар Беркут, його син Максим і спільнота, яка ставить спільну свободу вище за особисту вигоду. Твір розмірковує про солідарність, відповідальність, вірність і силу людей, що діють разом.",
            "pl": "Opowieść historyczna przenosi czytelnika w Karpaty XIII wieku, gdzie górska wspólnota przygotowuje się do obrony przed najazdem mongolskim. Mądry Zachar Berkut, jego syn Maksym i sąsiedzi stawiają wspólną wolność ponad osobistą korzyść. Utwór mówi o solidarności, odpowiedzialności, lojalności i sile wspólnego działania."
        }
    },
    {
        "title": "Кайдашева сім'я",
        "author": "Іван Нечуй-Левицький",
        "genre": "belarusian",
        "description": {
            "be": "Сям’я Кайдаша жыве звычайным вясковым жыццём, але дробныя спрэчкі паміж бацькамі, сынамі і нявесткамі паступова ператвараюцца ў зацяжныя сваркі. З гумарам і дакладнымі бытавымі дэталямі аўтар паказвае, як пыха, рэўнасць і нежаданне саступаць разбураюць блізкасць. Камедыйная на першы погляд гісторыя становіцца назіраннем за чалавечымі слабасцямі і сямейнымі адносінамі.",
            "ru": "Семья Кайдашей живёт обычной деревенской жизнью, но мелкие споры между родителями, сыновьями и невестками постепенно превращаются в затяжные ссоры. С юмором и точными бытовыми деталями автор показывает, как гордость, ревность и нежелание уступать разрушают близость. На первый взгляд комическая история становится наблюдением за человеческими слабостями и семейными отношениями.",
            "en": "The Kaydash family leads an ordinary village life, but small disagreements between parents, sons, and daughters-in-law grow into lasting feuds. With humor and vivid everyday detail, the author shows how pride, jealousy, and refusal to compromise can destroy closeness. Beneath the comedy lies a sharp portrait of family tensions and human weakness.",
            "uk": "Родина Кайдашів живе звичайним сільським життям, але дрібні суперечки між батьками, синами й невістками поступово переростають у тривалі сварки. З гумором і точними побутовими деталями автор показує, як гордість, ревнощі та небажання поступатися руйнують близькість. Комічна на перший погляд історія стає спостереженням за людськими слабкостями й родинними стосунками.",
            "pl": "Rodzina Kajdaszów prowadzi zwyczajne wiejskie życie, lecz drobne spory między rodzicami, synami i synowymi przeradzają się w długotrwałe kłótnie. Z humorem i realistycznymi szczegółami autor pokazuje, jak duma, zazdrość i niechęć do kompromisu niszczą bliskość. Pod komediową powierzchnią kryje się przenikliwy obraz rodzinnych napięć i ludzkich słabości."
        }
    },
    {
        "title": "Дом, в котором...",
        "author": "Мариам Петросян",
        "genre": "literary",
        "description": {
            "be": "Закрыты інтэрнат для дзяцей з асаблівымі лёсамі становіцца асобным светам са сваімі законамі, легендамі, мянушкамі і межамі. Яго насельнікі жывуць паміж звыклай рэальнасцю і таямнічай прасторай, якую кожны ўспрымае па-свойму. Раман не столькі вядзе да разгадкі, колькі паступова раскрывае складаную супольнасць, сяброўства, страх страты і патрэбу знайсці месца, дзе цябе прымаюць.",
            "ru": "Закрытый интернат для детей с непростыми судьбами превращается в отдельный мир со своими законами, легендами, прозвищами и границами. Его обитатели существуют между привычной реальностью и таинственным пространством, которое каждый воспринимает по-своему. Роман не столько ведёт к разгадке, сколько постепенно раскрывает сложное сообщество, дружбу, страх потери и потребность найти место, где тебя принимают.",
            "en": "A secluded boarding school for children with difficult pasts becomes a world of its own, complete with rules, legends, nicknames, and boundaries. Its residents move between ordinary reality and a mysterious realm each understands differently. Rather than offering a conventional puzzle to solve, the novel gradually reveals a close-knit community, the power of friendship, fear of loss, and the longing to belong.",
            "uk": "Закритий інтернат для дітей зі складними долями перетворюється на окремий світ із власними законами, легендами, прізвиськами й межами. Його мешканці існують між звичною реальністю та таємничим простором, який кожен сприймає по-своєму. Роман поступово розкриває складну спільноту, дружбу, страх втрати й потребу знайти місце, де тебе приймають.",
            "pl": "Zamknięta szkoła z internatem dla dzieci o trudnych losach staje się osobnym światem z własnymi prawami, legendami, przezwiskami i granicami. Jej mieszkańcy poruszają się między zwykłą rzeczywistością a tajemniczą przestrzenią, którą każdy rozumie inaczej. Powieść odsłania wspólnotę, przyjaźń, lęk przed utratą i pragnienie znalezienia miejsca, w którym można być zaakceptowanym."
        }
    },
    {
        "title": "Идиот",
        "author": "Фёдор Достоевский",
        "genre": "psychological",
        "description": {
            "be": "Князь Леў Мышкін вяртаецца ў Пецярбург пасля лячэння за мяжой і трапляе ў кола людзей, дзе грошы, рэпутацыя і жарсці часта важнейшыя за шчырасць. Яго адкрытасць і спагада сутыкаюцца з цынізмам, рэўнасцю і грамадскімі гульнямі. Дастаеўскі даследуе, ці можа абсалютна добры чалавек выжыць у свеце, які прымае дабрыню за слабасць, і якой цаной даецца маральная чысціня.",
            "ru": "Князь Лев Мышкин возвращается в Петербург после лечения за границей и оказывается среди людей, для которых деньги, репутация и страсти часто важнее искренности. Его открытость и сострадание сталкиваются с цинизмом, ревностью и светскими играми. Достоевский исследует, может ли по-настоящему добрый человек выжить в мире, который принимает доброту за слабость, и какой ценой даётся нравственная чистота.",
            "en": "Prince Lev Myshkin returns to St Petersburg after treatment abroad and enters a society where money, reputation, and passion often outweigh sincerity. His openness and compassion collide with cynicism, jealousy, and social intrigue. Dostoevsky asks whether a truly good person can survive in a world that mistakes kindness for weakness, and what moral purity may cost.",
            "uk": "Князь Лев Мишкін повертається до Петербурга після лікування за кордоном і потрапляє в середовище, де гроші, репутація та пристрасті часто важливіші за щирість. Його відкритість і співчуття стикаються з цинізмом, ревнощами й інтригами. Достоєвський досліджує, чи може по-справжньому добра людина вижити у світі, який вважає доброту слабкістю, і якою ціною дається моральна чистота.",
            "pl": "Książę Lew Myszkin wraca do Petersburga po leczeniu za granicą i trafia do środowiska, w którym pieniądze, reputacja i namiętności często znaczą więcej niż szczerość. Jego otwartość i współczucie zderzają się z cynizmem, zazdrością i intrygami. Dostojewski pyta, czy człowiek naprawdę dobry może przetrwać w świecie uznającym dobroć za słabość."
        }
    },
    {
        "title": "Фауст",
        "author": "Иоганн Вольфганг Гёте",
        "genre": "classics",
        "description": {
            "be": "Доктар Фаўст, расчараваны межамі чалавечых ведаў і ўласнага досведу, заключае здзелку з Мефістофелем, спадзеючыся атрымаць паўнату жыцця. Філасофская драма спалучае міф, трагедыю, іронію і разважанні пра навуку, каханне, уладу і адказнасць. У цэнтры — пытанне пра чалавечую прагу да бясконцага: ці здольны чалавек знайсці сэнс, не спыняючыся ў пошуку, і што ён гатовы за гэта аддаць.",
            "ru": "Доктор Фауст, разочарованный пределами человеческого знания и собственного опыта, заключает сделку с Мефистофелем, надеясь обрести полноту жизни. Философская драма соединяет миф, трагедию, иронию и размышления о науке, любви, власти и ответственности. В центре — человеческая жажда бесконечного: способен ли человек найти смысл, не прекращая поиска, и чем он готов за это заплатить.",
            "en": "Doctor Faust, frustrated by the limits of human knowledge and experience, makes a pact with Mephistopheles in search of a fuller life. Goethe's philosophical drama blends myth, tragedy, irony, and reflections on science, love, power, and responsibility. At its heart is humanity's restless desire for more: can meaning be found through ceaseless striving, and what price might that pursuit demand?",
            "uk": "Доктор Фауст, розчарований межами людського знання й власного досвіду, укладає угоду з Мефістофелем, сподіваючись пізнати повноту життя. Філософська драма поєднує міф, трагедію, іронію та роздуми про науку, кохання, владу й відповідальність. У центрі — невгамовне прагнення людини до більшого: чи можна знайти сенс у безперервному пошуку і якою буде його ціна.",
            "pl": "Doktor Faust, rozczarowany granicami ludzkiej wiedzy i doświadczenia, zawiera pakt z Mefistofelesem, pragnąc poznać pełnię życia. Dramat filozoficzny łączy mit, tragedię, ironię oraz refleksje o nauce, miłości, władzy i odpowiedzialności. W centrum znajduje się ludzkie dążenie do nieskończoności: czy sens można odnaleźć w nieustannym poszukiwaniu i jaką cenę trzeba za nie zapłacić?"
        }
    },
    {
        "title": "Цветы для Элджернона",
        "author": "Дэниел Киз",
        "genre": "science",
        "description": {
            "be": "Чарлі Гордан згаджаецца на эксперыментальную аперацыю, якая павінна павысіць яго інтэлект. Яго дзённікавыя запісы змяняюцца разам з успрыманнем свету: тое, што раней здавалася простым, набывае новы сэнс, а адносіны з людзьмі становяцца ўсё больш складанымі. Кніга ставіць пытанні пра годнасць, інтэлект, самоту, навуковую этыку і тое, ці вымяраецца чалавечая каштоўнасць здольнасцямі.",
            "ru": "Чарли Гордон соглашается на экспериментальную операцию, которая должна повысить его интеллект. Его дневниковые записи меняются вместе с восприятием мира: привычные вещи обретают новый смысл, а отношения с людьми становятся всё сложнее. Книга задаёт вопросы о достоинстве, интеллекте, одиночестве, научной этике и о том, измеряется ли ценность человека его способностями.",
            "en": "Charlie Gordon agrees to an experimental procedure designed to increase his intelligence. His diary entries change as his understanding of the world grows, and familiar relationships take on new meanings. The novel asks profound questions about dignity, intelligence, loneliness, scientific ethics, and whether a person's worth can ever be measured by ability.",
            "uk": "Чарлі Гордон погоджується на експериментальну операцію, що має підвищити його інтелект. Його щоденникові записи змінюються разом зі сприйняттям світу: звичні речі набувають нового сенсу, а стосунки з людьми стають дедалі складнішими. Книга порушує питання гідності, інтелекту, самотності, наукової етики та того, чи можна виміряти цінність людини її здібностями.",
            "pl": "Charlie Gordon zgadza się na eksperymentalny zabieg, który ma zwiększyć jego inteligencję. Jego dziennik zmienia się wraz ze sposobem postrzegania świata, a znajome relacje nabierają nowych znaczeń. Powieść stawia pytania o godność, inteligencję, samotność, etykę nauki i o to, czy wartość człowieka można mierzyć jego zdolnościami."
        }
    },
    {
        "title": "1984",
        "author": "Джордж Оруэлл",
        "genre": "fantasy",
        "description": {
            "be": "У таталітарнай дзяржаве Акіяніяй кіруе Партыя, якая кантралюе інфармацыю, мову, мінулае і нават прыватныя думкі грамадзян. Уінстан Сміт спрабуе захаваць уласную памяць і праўду, але супраціў сістэме аказваецца небяспечным і складаным. Антыўтопія даследуе механізмы прапаганды, назірання і перапісвання гісторыі, нагадваючы пра каштоўнасць свабоды і крытычнага мыслення.",
            "ru": "В тоталитарной Океании правящая партия контролирует информацию, язык, прошлое и даже частные мысли граждан. Уинстон Смит пытается сохранить собственную память и правду, но сопротивление системе оказывается опасным и мучительно сложным. Антиутопия исследует пропаганду, тотальную слежку и переписывание истории, напоминая о ценности свободы, языка и критического мышления.",
            "en": "In the totalitarian state of Oceania, the Party controls information, language, history, and even private thought. Winston Smith tries to preserve his memory and sense of truth, but resistance proves dangerous and difficult. Orwell's dystopia examines propaganda, surveillance, and the rewriting of history, warning how fragile freedom and independent thought can be.",
            "uk": "У тоталітарній Океанії правляча партія контролює інформацію, мову, минуле й навіть приватні думки громадян. Вінстон Сміт намагається зберегти власну пам’ять і правду, але опір системі виявляється небезпечним і складним. Антиутопія досліджує пропаганду, стеження та переписування історії, нагадуючи про цінність свободи й критичного мислення.",
            "pl": "W totalitarnej Oceanii Partia kontroluje informacje, język, przeszłość, a nawet prywatne myśli obywateli. Winston Smith próbuje ocalić własną pamięć i prawdę, lecz opór okazuje się niebezpieczny. Dystopia ukazuje propagandę, inwigilację i fałszowanie historii, przypominając o kruchości wolności i niezależnego myślenia."
        }
    },
    {
        "title": "Волхв",
        "author": "Джон Фаулз",
        "genre": "mystery",
        "description": {
            "be": "Малады англічанін Нікалас Урф прымае працу на грэчаскім востраве і знаёміцца з таямнічым мільянерам Конхісам. Паступова ён трапляе ў серыю псіхалагічных пастановак, дзе ролі, праўда і выдумка пастаянна мяняюцца месцамі. Раман ператвараецца ў інтэлектуальную гульню пра свабоду волі, маніпуляцыю, каханне і межы самапазнання: чытачу, як і герою, даводзіцца сумнявацца ў кожнай версіі падзей.",
            "ru": "Молодой англичанин Николас Эрфе приезжает преподавать на греческий остров и знакомится с загадочным миллионером Кончисом. Постепенно он оказывается участником психологических постановок, в которых роли, правда и вымысел постоянно меняются местами. Роман становится интеллектуальной игрой о свободе воли, манипуляции, любви и границах самопознания: читателю, как и герою, приходится сомневаться в каждой версии происходящего.",
            "en": "Young Englishman Nicholas Urfe takes a teaching post on a Greek island and meets the enigmatic millionaire Conchis. He is gradually drawn into elaborate psychological performances where roles, truth, and fiction continually shift. The novel becomes an intellectual game about free will, manipulation, love, and self-knowledge, forcing readers to question every version of events.",
            "uk": "Молодий англієць Ніколас Ерфе приїздить викладати на грецький острів і знайомиться із загадковим мільйонером Кончісом. Поступово він стає учасником психологічних вистав, у яких ролі, правда й вигадка постійно міняються місцями. Роман перетворюється на інтелектуальну гру про свободу волі, маніпуляцію, кохання та самопізнання, змушуючи сумніватися в кожній версії подій.",
            "pl": "Młody Anglik Nicholas Urfe przyjmuje posadę nauczyciela na greckiej wyspie i poznaje tajemniczego milionera Conchisa. Stopniowo zostaje wciągnięty w psychologiczne inscenizacje, w których role, prawda i fikcja nieustannie się zmieniają. Powieść staje się intelektualną grą o wolnej woli, manipulacji, miłości i samopoznaniu, zmuszając czytelnika do podważania każdej wersji wydarzeń."
        }
    },
    {
        "title": "Сто лет одиночества",
        "author": "Габриэль Гарсиа Маркес",
        "genre": "literary",
        "description": {
            "be": "Гісторыя некалькіх пакаленняў сям’і Буэндыя разгортваецца ў выдуманым мястэчку Маконда, дзе незвычайнае ўспрымаецца як частка штодзённасці. Асабістыя лёсы герояў паўтараюцца і разыходзяцца, а гісторыя сям’і адлюстроўвае нараджэнне, росквіт і заняпад цэлага свету. Магічны рэалізм Маркеса спалучае міф, палітыку, каханне і памяць у разважанні пра час, адзіноту і непазбежнасць паўтарэння.",
            "ru": "История нескольких поколений семьи Буэндиа разворачивается в вымышленном городке Макондо, где чудесное воспринимается как часть повседневности. Судьбы героев повторяются и расходятся, а история семьи отражает рождение, расцвет и упадок целого мира. Магический реализм Маркеса соединяет миф, политику, любовь и память в размышлении о времени, одиночестве и неизбежности повторения.",
            "en": "Several generations of the Buendía family live out their intertwined destinies in the fictional town of Macondo, where extraordinary events feel part of everyday life. Their family history mirrors the birth, flourishing, and decline of an entire world. Márquez blends myth, politics, love, and memory into a magical-realist meditation on time, solitude, and the cycles of history.",
            "uk": "Історія кількох поколінь родини Буендіа розгортається у вигаданому містечку Макондо, де дивовижне сприймається як частина повсякдення. Долі героїв повторюються й розходяться, а історія родини відображає народження, розквіт і занепад цілого світу. Магічний реалізм Маркеса поєднує міф, політику, кохання та пам’ять у роздумах про час, самотність і повторення історії.",
            "pl": "Losy kilku pokoleń rodziny Buendía rozgrywają się w fikcyjnym miasteczku Macondo, gdzie niezwykłe wydarzenia są częścią codzienności. Historie bohaterów powracają i rozchodzą się, a dzieje rodziny odzwierciedlają narodziny, rozkwit i upadek całego świata. Márquez łączy mit, politykę, miłość i pamięć w magiczno-realistycznej refleksji o czasie, samotności i powtarzalności historii."
        }
    },
    {
        "title": "Тайная история",
        "author": "Донна Тартт",
        "genre": "mystery",
        "description": {
            "be": "Група студэнтаў невялікага каледжа захапляецца старажытнагрэчаскай культурай і замыкаецца ў коле ўласных інтэлектуальных амбіцый. Пад кіраўніцтвам эксцэнтрычнага выкладчыка яны пераступаюць маральную мяжу, пасля чаго іх сяброўства пачынае разбурацца пад цяжарам таямніцы і віны. Гэта дэтэктыў наадварот: важна не столькі высветліць, хто здзейсніў злачынства, колькі зразумець, як людзі да яго прыйшлі і што яно зрабіла з імі.",
            "ru": "Группа студентов небольшого колледжа увлекается античной культурой и замыкается в кругу собственных интеллектуальных амбиций. Под влиянием эксцентричного преподавателя они переступают нравственную черту, после чего дружба начинает разрушаться под тяжестью тайны и вины. Это детектив наоборот: важно не столько узнать, кто совершил преступление, сколько понять, как герои к нему пришли и что оно с ними сделало.",
            "en": "A group of students at a small college become absorbed in classical culture and their own intellectual ambitions. Under the influence of an eccentric professor, they cross a moral boundary, and their friendship begins to fracture under the weight of secrecy and guilt. This is a reverse detective story: the question is not simply who committed the crime, but how they arrived there and what it does to them.",
            "uk": "Група студентів невеликого коледжу захоплюється античною культурою та замикається у світі власних інтелектуальних амбіцій. Під впливом ексцентричного викладача вони переступають моральну межу, після чого дружба руйнується під тягарем таємниці й провини. Це детектив навпаки: важливо не лише з’ясувати, хто скоїв злочин, а й зрозуміти, як герої до нього дійшли та що він із ними зробив.",
            "pl": "Grupa studentów niewielkiej uczelni fascynuje się antykiem i zamyka we własnych intelektualnych ambicjach. Pod wpływem ekscentrycznego wykładowcy przekraczają granicę moralną, a ich przyjaźń zaczyna rozpadać się pod ciężarem tajemnicy i winy. To odwrócony kryminał: ważne jest nie tylko, kto popełnił zbrodnię, lecz także jak do niej doszło i jak odmieniła sprawców."
        }
    },
    {
        "title": "Имя розы",
        "author": "Умберто Эко",
        "genre": "mystery",
        "description": {
            "be": "У XIV стагоддзі францысканец Вільгельм Баскервільскі і яго малады памочнік прыбываюць у італьянскае абацтва, дзе адбываюцца загадкавыя смерці. Расследаванне вядзе іх у лабірынт бібліятэкі і ў спрэчкі пра веру, веды, уладу і права на смех. Эка спалучае гістарычны дэтэктыў з філасофскім раманам, паказваючы, як кнігі могуць захоўваць веды і адначасова станавіцца прадметам барацьбы.",
            "ru": "В XIV веке францисканец Вильгельм Баскервильский и его молодой помощник прибывают в итальянское аббатство, где происходят загадочные смерти. Расследование приводит их в лабиринт библиотеки и в споры о вере, знании, власти и праве на смех. Эко соединяет исторический детектив с философским романом, показывая, как книги могут хранить знания и одновременно становиться предметом борьбы.",
            "en": "In the fourteenth century, Franciscan friar William of Baskerville and his young companion arrive at an Italian abbey troubled by mysterious deaths. Their investigation leads into a labyrinthine library and debates about faith, knowledge, power, and the right to laughter. Eco combines a historical mystery with philosophical reflection on books as vessels of knowledge and objects of conflict.",
            "uk": "У XIV столітті францисканець Вільгельм Баскервільський та його молодий помічник прибувають до італійського абатства, де стаються загадкові смерті. Розслідування веде їх до лабіринту бібліотеки та суперечок про віру, знання, владу й право на сміх. Еко поєднує історичний детектив із філософським романом про книжки як сховище знань і предмет боротьби.",
            "pl": "W XIV wieku franciszkanin Wilhelm z Baskerville i jego młody pomocnik przybywają do włoskiego opactwa, w którym dochodzi do tajemniczych śmierci. Śledztwo prowadzi ich do labiryntu biblioteki i sporów o wiarę, wiedzę, władzę oraz prawo do śmiechu. Eco łączy kryminał historyczny z refleksją filozoficzną o książkach jako źródłach wiedzy i przedmiotach konfliktu."
        }
    },
    {
        "title": "Граф Монте-Кристо",
        "author": "Александр Дюма",
        "genre": "adventure",
        "description": {
            "be": "Малады марак Эдмон Дантэс напярэдадні вяселля становіцца ахвярай даносу і без суда трапляе ў замак Іф. Пасля доўгіх гадоў зняволення яму ўдаецца збегчы, знайсці скарб і вярнуцца ў свет пад новым імем. Прыгодніцкі раман пра здраду, цярпенне і помсту паступова ператвараецца ў разважанне пра справядлівасць: ці можа чалавек караць іншых, не страціўшы ўласную чалавечнасць.",
            "ru": "Молодой моряк Эдмон Дантес накануне свадьбы становится жертвой доноса и без суда попадает в замок Иф. После долгих лет заключения ему удаётся бежать, найти сокровище и вернуться в общество под новым именем. Приключенческий роман о предательстве, терпении и мести постепенно превращается в размышление о справедливости: может ли человек вершить возмездие, не утратив собственной человечности.",
            "en": "Young sailor Edmond Dantès is betrayed on the eve of his wedding and imprisoned without trial in the Château d’If. After years in captivity, he escapes, discovers a treasure, and returns to society under a new identity. This sweeping adventure about betrayal, endurance, and revenge becomes a meditation on justice and whether a person can punish others without losing their own humanity.",
            "uk": "Молодий моряк Едмон Дантес напередодні весілля стає жертвою доносу й без суду потрапляє до замку Іф. Після багатьох років ув’язнення йому вдається втекти, знайти скарб і повернутися у світ під новим ім’ям. Пригодницький роман про зраду, терпіння та помсту поступово стає роздумом про справедливість: чи може людина карати інших, не втративши власної людяності.",
            "pl": "Młody marynarz Edmond Dantès zostaje zdradzony w przeddzień ślubu i bez procesu trafia do zamku If. Po latach więzienia ucieka, odnajduje skarb i wraca do świata pod nową tożsamością. Powieść przygodowa o zdradzie, wytrwałości i zemście staje się refleksją nad sprawiedliwością: czy można wymierzać karę, nie tracąc własnego człowieczeństwa."
        }
    },
    {
        "title": "На Западном фронте без перемен",
        "author": "Эрих Мария Ремарк",
        "genre": "historical",
        "description": {
            "be": "Маладыя нямецкія школьнікі ідуць на фронт, веруючы ў патрыятычныя лозунгі, але хутка сутыкаюцца з брудам акопаў, страхам і штодзённай стратай людзей. Апавяданне Паўля Боймера паказвае вайну без гераізацыі — як досвед, які разбурае цела, мову і будучыню цэлага пакалення. Раман гаворыць пра сяброўства, адчужэнне і немагчымасць вярнуцца да ранейшага жыцця.",
            "ru": "Молодые немецкие школьники уходят на фронт, веря патриотическим лозунгам, но быстро сталкиваются с грязью окопов, страхом и постоянной гибелью товарищей. Рассказ Пауля Боймера показывает войну без героизации — как опыт, который разрушает тело, язык и будущее целого поколения. Роман говорит о фронтовом братстве, отчуждении и невозможности вернуться к прежней жизни.",
            "en": "Young German schoolboys go to war believing patriotic slogans, only to face trench mud, fear, and the constant loss of comrades. Through Paul Bäumer's experience, Remarque depicts war without glorification: as a force that destroys the bodies, language, and future of a generation. The novel explores comradeship, alienation, and the impossibility of returning to ordinary life.",
            "uk": "Молоді німецькі школярі йдуть на фронт, вірячи патріотичним гаслам, але швидко стикаються з окопним брудом, страхом і постійною загибеллю товаришів. Історія Пауля Боймера показує війну без героїзації — як досвід, що руйнує тіло, мову й майбутнє цілого покоління. Роман говорить про фронтове братерство, відчуження та неможливість повернутися до колишнього життя.",
            "pl": "Młodzi niemieccy uczniowie idą na front, wierząc patriotycznym hasłom, lecz szybko poznają błoto okopów, strach i nieustanną śmierć towarzyszy. Historia Paula Bäumera ukazuje wojnę bez heroizacji — jako doświadczenie niszczące ciało, język i przyszłość całego pokolenia. Powieść mówi o żołnierskiej przyjaźni, wyobcowaniu i niemożności powrotu do dawnego życia."
        }
    },
    {
        "title": "Пикник на обочине",
        "author": "Аркадий и Борис Стругацкие",
        "genre": "science",
        "description": {
            "be": "Пасля наведвання Зямлі іншапланетнікамі застаюцца Зоны — небяспечныя тэрыторыі, дзе дзейнічаюць невядомыя законы і з’яўляюцца незразумелыя чалавеку артэфакты. Сталкер Рэдрык Шухарт рызыкуе жыццём, пранікаючы ў Зону дзеля рэдкіх знаходак, але кожны паход прымушае яго сутыкацца з уласнымі жаданнямі і адказнасцю. Фантастычная прыгода паступова становіцца філасофскай гісторыяй пра чалавечую прагнасць, надзею, невядомасць і цану выканання жаданняў.",
            "ru": "После посещения Земли инопланетянами остаются Зоны — опасные территории с неизвестными законами и артефактами, смысл которых людям не удаётся понять. Сталкер Рэдрик Шухарт рискует жизнью, проникая туда ради редких находок, но каждый поход заставляет его сталкиваться с собственными желаниями и ответственностью. Фантастическое приключение постепенно становится философской историей о человеческой жадности, надежде, непостижимом и цене исполнения желаний.",
            "en": "After an unexplained alien visitation, dangerous Zones remain across Earth, governed by unknown laws and filled with artifacts humans cannot understand. Stalker Redrick Schuhart risks his life entering the Zone in search of valuable finds, but every expedition confronts him with his own desires and responsibilities. The science-fiction adventure becomes a philosophical story about greed, hope, the unknowable, and the cost of having one's wishes fulfilled.",
            "uk": "Після відвідин Землі прибульцями залишаються Зони — небезпечні території з невідомими законами й артефактами, сенс яких люди не можуть збагнути. Сталкер Редрік Шухарт ризикує життям, проникаючи туди заради рідкісних знахідок, але кожен похід змушує його зіткнутися з власними бажаннями та відповідальністю. Фантастична пригода стає філософською історією про жадібність, надію, незбагненне й ціну здійснення бажань.",
            "pl": "Po tajemniczej wizycie obcych na Ziemi pozostają Strefy — niebezpieczne obszary o nieznanych prawach, pełne artefaktów niezrozumiałych dla ludzi. Stalker Redrick Schuhart ryzykuje życie, wchodząc do Strefy w poszukiwaniu cennych znalezisk, lecz każda wyprawa konfrontuje go z własnymi pragnieniami i odpowiedzialnością. Fantastyczna przygoda staje się filozoficzną opowieścią o chciwości, nadziei, niepoznawalnym i cenie spełnionych życzeń."
        }
    }
]


def random_book() -> dict:
    return random.choice(BOOKS)


def format_book(book: dict, lang: str) -> str:
    description = book["description"].get(lang) or book["description"]["ru"]
    return f"📚 {book['title']}\n✍️ {book['author']}\n\n{description}"


GENRES = {
    "belarusian": {"be":"Беларуская літаратура","ru":"Белорусская литература","en":"Belarusian literature","uk":"Білоруська література","pl":"Literatura białoruska"},
    "classics": {"be":"Класіка","ru":"Классика","en":"Classics","uk":"Класика","pl":"Klasyka"},
    "psychological": {"be":"Псіхалагічная проза","ru":"Психологическая проза","en":"Psychological fiction","uk":"Психологічна проза","pl":"Proza psychologiczna"},
    "fantasy": {"be":"Фантастыка і фэнтэзі","ru":"Фантастика и фэнтези","en":"Science fiction & fantasy","uk":"Фантастика й фентезі","pl":"Fantastyka i fantasy"},
    "science": {"be":"Навуковая фантастыка","ru":"Научная фантастика","en":"Science fiction","uk":"Наукова фантастика","pl":"Science fiction"},
    "mystery": {"be":"Таямніцы і трылеры","ru":"Тайны и триллеры","en":"Mystery & thrillers","uk":"Таємниці й трилери","pl":"Tajemnice i thrillery"},
    "adventure": {"be":"Прыгоды","ru":"Приключения","en":"Adventure","uk":"Пригоди","pl":"Przygoda"},
    "historical": {"be":"Гістарычная проза","ru":"Историческая проза","en":"Historical fiction","uk":"Історична проза","pl":"Proza historyczna"},
    "literary": {"be":"Сучасная літаратура","ru":"Современная проза","en":"Literary fiction","uk":"Сучасна проза","pl":"Proza współczesna"},
}


def books_by_genre(genre: str) -> list:
    return [book for book in BOOKS if book.get("genre") == genre]


def genre_label(genre: str, lang: str) -> str:
    return GENRES.get(genre, GENRES["literary"]).get(lang) or GENRES.get(genre, GENRES["literary"])["ru"]
