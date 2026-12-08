import genanki

kanji = [
    ["暑", "ショ", "あつ(い)*", "hot (temperature)", "Sun + Someone", "Set1"],
    ["忙", "ボウ", "いそが(しい)*", "busy", "Soul + Death", "Set1"],
    ["駅", "エキ*", "-", "station", "Horse + Shrimp", "Set1"],
    ["喜", "キ", "よろこ(ぶ), よろこ(び)*", "happy, joyful", "Drum + Mouth", "Set1"],
    ["願", "ガン", "ねが(う), ねが(い)*", "wish, request", "Original + Geoduck", "Set1"],
    ["回", "カイ*, エ", "まわ(る), まわ(す)", "turn, times", "Mouth", "Set1"],
    ["勝", "ショウ*", "か(つ)*, まさ(る)", "to win, victory", "Moon + Gladiator + Power", "Set1"],
    ["感", "カン(じる)*", "-", "to feel, emotion", "Slide + Drunkard + Creeper + Heart", "Set1"],
    ["件", "ケン*", "-", "matter, case", "Leader + Cow", "Set1"],
    ["合", "ゴウ, ガッ, カッ", "あ(う), あ(わす), あ(わせる), あい*", "to fit, to match", "Suit", "Set1"],
    ["末", "マツ*, バツ", "すえ", "end, tip", "Jet", "Set1"],
    ["張", "チョウ*", "は(る)", "to stretch, to spread", "Bow + Long", "Set1"],
    ["選", "セン*", "えら(ぶ)*", "to choose, to select", "Scooter + Oneself + Together", "Set1 Set4"],
    ["村", "ソン", "むら*", "village", "Tree + Measurement", "Set1"],
    ["化", "カ*, ケ", "ば(ける), ば(かす)", "change, to disguise, to bewitch", "Leader + Spoon", "Set1"],
    ["負", "フ", "ま(ける)*, ま(かす), お(う)", "to lose", "Prison + Shellfish", "Set1"],
    ["迎", "ゲイ", "むか(える)*", "to meet (at airport, etc.), to welcome", "Scooter + Cat Pirate", "Set1"],
    ["優", "ユウ*", "やさ(しい), すぐ(れる)", "kind, good, to excel", "Leader + Hundred + Forehead + Heart + Winter", "Set1"],
    ["弱", "ジャク", "よわ(い)*, よわ(る), よわ(まる), よわ(める)", "weak", "Bow + Ice", "Set1"],
    ["若", "ジャク, ニャク", "わか(い)*, も(しくは)", "young", "Flowers + Right", "Set1"],
    ["場", "ジョウ*", "ば", "place, location, field", "Dirt + Easy", "Set1"],
    ["手", "シュ*", "て, た", "hand, player", "Hand", "Set1"],
    ["対", "タイ*, ツイ", "-", "versus, opposite, against", "Writing + Measurement", "Set1"],
    ["危", "キ", "あぶ(ない)*, あや(うい), あや(ぶむ)", "dangerous", "Prison + Cliff + Snake", "Set1"],
    ["石", "セキ, シャク, コク", "いし*", "stone", "Stone", "Set1"],
    ["客", "キャク*, カク", "-", "customer, guest", "Roof + Winter + Mouth", "Set1"],
    ["決", "ケツ", "き(める)*, き(まる)", "to decide", "Tsunami + Person + Hook", "Set1"],
    ["給", "キュウ*", "-", "to supply, to provide, salary", "Thread + Suit", "Set1"],
    ["公", "コウ*", "おおやけ", "public, fair", "Fins + Private", "Set1"],
    ["園", "エン*", "その", "garden, park", "Mouth + Zombie", "Set1"],
    ["交", "コウ*", "まじ(わる), まじ(える), ま(じる), ま(ざる), ま(ぜる), か(う), か(わす)", "crossing, interaction", "Lid + Father", "Set1"],
    ["静", "セイ, ジョウ", "しず, しず(か)*, しず(まる), しず(める)", "quiet", "Blue + Conflict", "Set1"],
    ["然", "ゼン*, ネン", "-", "condition, situation", "Moon + Dog + Boil", "Set1"],
    ["駐", "チュウ*", "-", "to stay, to park", "Horse + Master", "Set1"],
    ["勤", "キン*, ゴン", "つと(める)*, つと(まる)", "to work for, to do a duty", "Boot + Power", "Set1"],
    ["遠", "エン, オン", "とお(い)*", "distant, far", "Scooter + Zombie", "Set1"],
    ["庭", "テイ*", "にわ*", "garden, household", "Canopy + Yoga + King", "Set1 Set2"],
    ["便", "ベン*, ビン*", "たよ(り)", "convenience, flight, mail", "Leader + Ground + Rice Paddy + Treasure", "Set1 Set4"],
    ["利", "リ*", "き(く)", "good, useful, profit", "Grain + Knife", "Set1"],
    ["菜", "サイ*", "な", "side dish, vegetable", "Flowers + Cleat + Tree", "Set1"],
    ["賃", "チン*", "-", "to hire, charge, rent", "Leader + King + Shellfish", "Set1"],
    ["招", "ショウ*", "まね(く)", "to invite", "Fingers + Call", "Set1"],
    ["待", "タイ*", "ま(つ)*", "wait, to wait", "Loiter + Temple", "Set1 Set3"],
    ["自", "ジ, シ*", "みずか(ら)", "self, oneself", "Self", "Set1"],
    ["家", "カ, ケ", "いえ, や*", "house, home", "Roof + Pig", "Set1"],
    ["番", "バン*", "-", "number", "Sickle + Rice Paddy", "Set2"],
    ["菓", "カ, かし*", "-", "confectionery, fruit", "Flowers + Fruit", "Set2"],
    ["米", "ベイ, マイ", "こめ*", "rice", "Rice", "Set2"],
    ["軽", "ケイ", "かる(い)*, かろ(やか)", "light", "Car + Tombstone", "Set2"],
    ["果", "カ", "は(たす), は(てる), は(て), くだ*", "fruit, to achieve", "Fruit", "Set2"],
    ["健", "ケン*", "すこ(やか)", "healthy", "Leader + Yoga + Brush", "Set2"],
    ["康", "コウ*", "-", "healthy, restful", "Canopy + Brush + Water", "Set2"],
    ["材", "ザイ*", "-", "wood, lumber, material", "Tree + Genius", "Set2"],
    ["信", "シン*", "-", "to believe, belief", "Leader + Say", "Set2"],
    ["調", "チョウ*", "しら(べる), ととの(う), ととの(える)", "to examine, condition", "Say + Circumference", "Set2"],
    ["妻", "サイ", "つま*", "wife, (my) wife", "Ground + Brush + Woman", "Set2"],
    ["定", "テイ*, ジョウ", "さだ(める), さだ(まる), さだ(か)", "to be fixed, rule", "Roof + Correct", "Set2"],
    ["苦", "ク", "くる(しい), くる(しむ), くる(しめる), にが(い)*, にが(る)", "bitter, hard, to suffer", "Flowers + Old", "Set2"],
    ["量", "リョウ*", "はか(る)", "quantity, amount", "Dawn + Village", "Set2"],
    ["和", "ワ*, オ", "やわ(らぐ), やわ(らげる), なご(む), なご(やか)", "peaceful, Japanese", "Grain + Mouth", "Set2"],
    ["子", "シ*, ス", "こ", "child", "Child", "Set2"],
    ["朝", "チョウ*", "あさ", "morning", "Cross + Sun + Moon", "Set2"],
    ["昼", "チュウ*", "ひる", "noon, daytime", "Shrimp + Sun + Ground", "Set2"],
    ["魚", "ギョ", "うお, さかな, ざかな*", "fish", "Fish", "Set2"],
    ["受", "ジュ", "う(ける)*, う(かる)", "to receive, accept", "Cleat + Forehead + Stool", "Set2"],
    ["形", "ケイ*, ギョウ", "かた, かたち*", "shape, figure, form", "Lantern + Hair", "Set2"],
    ["機", "キ*", "はた", "loom, machine, opportunity", "Tree + Poop + Drunkard + Person", "Set2"],
    ["科", "カ*", "-", "department, course", "Grain + Ladle", "Set2"],
    ["計", "ケイ*", "はか(る), はか(らう)", "measure, plan", "Say + Cross", "Set2"],
    ["参", "サン*", "まい(る)", "to visit, to participate", "Private + Big + Hair", "Set2"],
    ["加", "カ*", "くわ(える), くわ(わる)", "to add, to join", "Power + Mouth", "Set2"],
    ["初", "ショ*", "はじ(め), はじ(めて), はつ, うい, そ(める)", "first", "Spirit + Sword", "Set2"],
    ["級", "キュウ*", "-", "class, rank, grade", "Thread + Escalator", "Set2"],
    ["成", "セイ*, ジョウ", "な(る), な(す)", "to become, to accomplish", "Drunkard + Sword", "Set2"],
    ["績", "セキ*", "-", "to spin, feat, grades", "Thread + Blame", "Set2"],
    ["法", "ホウ*, ポウ*, ハッ, ホッ", "-", "law, method, model", "Tsunami + Past", "Set2"],
    ["難", "ナン", "かた(い), むずか(しい)*", "difficult", "Chinese + Turkey", "Set2"],
    ["画", "ガ, カク*", "-", "stroke, plan, picture", "Leaf + Rice Paddy + Box", "Set2"],
    ["通", "ツウ(じる)*, ツ", "とお(る), とお(す), かよ(う)", "to pass through, to be understood", "Scooter + Mama + Task", "Set2"],
    ["母", "ボ*", "はは", "mother", "Sun + Drop", "Set2"],
    ["学", "ガク", "まな(ぶ)*", "to learn, study", "Viking + Child", "Set2"],
    ["中", "チュウ*", "なか", "middle, inside, intermediate", "Middle", "Set2"],
    ["上", "ジョウ*, ショウ", "うえ, うわ, かみ, あ(げる), あ(がる), のぼ(る), のぼ(せる), のぼ(す)", "up, above, advanced", "Toe + Ground", "Set2"],
    ["相", "ソウ*, ショウ", "あい*", "each other, minister, mutual", "Tree + Eye", "Set2 Set3"],
    ["妹", "マイ", "いもうと*", "younger sister", "Woman + Jet", "Set2"],
    ["祝", "シュク, シュウ", "いわ(う)*", "to celebrate", "Spirit + Older Brother", "Set2"],
    ["価", "カ*", "あたい", "value, price", "Leader + Helicopter", "Set2"],
    ["値", "チ", "ね*, あたい", "value, price", "Leader + Fix", "Set2"],
    ["観", "カン*", "-", "watch, see, view", "Arrow + Turkey + See", "Set2"],
    ["銀", "ギン*", "-", "silver", "Gold + Root", "Set2"],
    ["式", "シキ*", "-", "ceremony, formula", "Ceremony + Construction", "Set2"],
    ["幸", "コウ", "さいわ(い), さち, しあわ(せ)*", "happiness", "Lid + Spicy", "Set2"],
    ["席", "セキ*", "-", "seat", "Yurt + Towel", "Set2"],
    ["準", "ジュン*", "-", "standard, semi", "Tsunami + Turkey + Cross", "Set3"],
    ["備", "ビ*", "そな(える), そな(わる)", "to prepare, to equip", "Leader + Flowers + Cliff + Task", "Set3"],
    ["紹", "ショウ*", "-", "to inherit, to introduce", "Thread + Call", "Set3"],
    ["介", "カイ*", "-", "to intervene, to help", "Jammed In", "Set3"],
    ["状", "ジョウ*", "-", "document, situation", "Icicle + Dog", "Set3"],
    ["性", "セイ*, ショウ", "-", "nature, gender", "Soul + Life", "Set3"],
    ["祭", "サイ", "まつ(る), まつ(り)*", "festival", "Tent + Jackhammer", "Set3"],
    ["森", "シン", "もり*", "forest", "Tree", "Set3"],
    ["由", "ユ, ユウ*, ユイ", "よし", "reason, cause", "Cross + Mouth", "Set3"],
    ["練", "レン*", "ね(る)", "to knead, to get used to, practice", "Thread + East", "Set3"],
    ["出", "シュツ*, シュ*, スイ", "で(る), だ(す)", "to go out, to attend, exit, export", "Mountain", "Set3 Set4"],
    ["女", "ジョ*, ニョ, ニョウ", "おんな, め", "woman, female", "Woman", "Set3"],
    ["男", "ダン*, ナン", "おとこ", "man, male", "Rice Paddy + Power", "Set3"],
    ["代", "ダイ*, タイ", "か(わる), か(える), よ, しろ", "age, generation, substitute", "Leader + Ceremony", "Set3"],
    ["酒", "シュ", "さけ*, さか", "alcohol, sake", "Tsunami + Alcohol", "Set3"],
    ["夫", "フ, フウ", "おっと*", "husband", "Husband", "Set3"],
    ["答", "トウ", "こた(える)*, こた(え)", "answer, to answer", "Bamboo + Suit", "Set3"],
    ["職", "ショク*", "-", "job, part, employment", "Ear + Sound + Drunkard", "Set3"],
    ["配", "ハイ*, パイ*", "くば(る)", "to deliver, to arrange", "Alcohol + Oneself", "Set3"],
    ["座", "ザ", "すわ(る)*", "sit, seat", "Canopy + Person + Dirt", "Set3"],
    ["談", "ダン*", "-", "to talk, story", "Say + Fire", "Set3"],
    ["関", "カン*", "せき, かか(わる)", "checkpoint, to concern", "Gate + Horns + Heaven", "Set3"],
    ["係", "ケイ*", "かか(る), かかり", "person in charge, to be involved", "Leader + Ground + Thread", "Set3"],
    ["例", "レイ*", "たと(える)", "example", "Leader + Yakuza + Knife", "Set3"],
    ["愛", "アイ*", "-", "love", "Cleat + Forehead + Heart + Winter", "Set3"],
    ["今", "コン*, キン", "いま", "now, present", "Now", "Set3"],
    ["後", "ゴ*, コウ", "のち, うし(ろ), あと, おく(れる)", "after, behind, later", "Loiter + Poop + Winter", "Set3"],
    ["親", "シン*", "おや, した(しい), した(しむ)", "parent, close, intimacy", "Stand + Tree + See", "Set3"],
    ["友", "ユウ*", "とも", "friend", "Narwhal + Stool", "Set3"],
    ["間", "カン, ケン, ゲン*", "あいだ, ま", "interval, space, human", "Gate + Sun", "Set3"],
    ["恋", "レン*", "こ(う), こい, こい(しい)", "romance, love", "Red + Heart", "Set3"],
    ["付", "フ", "つ(ける), つ(く), つけ*", "to stick, to add", "Leader + Measurement", "Set3"],
    ["送", "ソウ", "おく(る)*, おく(り)*", "send, see off", "Scooter + Horns + Heaven", "Set3 Set4"],
    ["航", "コウ*", "-", "ship, to sail", "Boat + Lid + Table", "Set3"],
    ["号", "ゴウ*", "-", "number, title", "Mouth + Ground + Prison", "Set3"],
    ["説", "セツ*, ゼイ", "と(く)", "assertion, explanation", "Say + Guard", "Set3"],
    ["助", "ジョ", "たす(ける)*, たす(かる), すけ", "to help", "Top Hat + Power", "Set3"],
    ["続", "ゾク", "つづ(く), つづ(ける), つづ(き)*", "to continue", "Thread + Sell", "Set3"],
    ["到", "トウ*", "-", "to reach, to arrive", "Mole + Knife", "Set3"],
    ["記", "キ*", "しる(す)", "to write, description", "Say + Oneself", "Set3"],
    ["荷", "カ", "に*", "baggage, load", "Flowers + Leader + Lip Ring", "Set3"],
    ["飛", "ヒ*", "と(ぶ), と(ばす)", "fly", "Fly", "Set3"],
    ["変", "ヘン*", "か(わる), か(える)", "to change, unusual", "Red + Winter", "Set3"],
    ["更", "コウ*", "さら, ふ(ける), ふ(かす)", "to change, further", "Ground + Rice Paddy + Treasure", "Set3"],
    ["予", "ヨ*", "あらかじ(め)", "beforehand, oneself", "Mama + Street", "Set3"],
    ["用", "ヨウ*", "もち(いる)", "use", "Task", "Set3"],
    ["歴", "レキ*", "-", "experience, history", "Cliff + Tree + Stop", "Set3"],
    ["史", "シ*", "-", "history, record", "History", "Set3"],
    ["忘", "ボウ", "わす(れる), わす(れ)*", "to forget", "Death + Heart", "Set3"],
    ["開", "カイ*", "ひら(く), ひら(ける), あ(く), あ(ける)", "to open, start", "Gate + Lantern", "Set3"],
    ["始", "シ*", "はじ(める), はじ(まる)", "to begin, start", "Woman + Machine", "Set3"],
    ["帰", "キ*", "かえ(る), かえ(す)", "to return", "Knife + Wolverine + Forehead + Towel", "Set3"],
    ["発", "ハツ, ホツ, パツ*", "-", "departure, emit, start", "Tent + Lantern", "Set3"],
    ["明", "メイ*, ミョウ", "あ(かり), あか(るい), あか(るむ), あか(らむ), あき(らか), あ(ける), あ(く), あ(くる), あ(かす)", "bright, light, clear", "Sun + Moon", "Set4"],
    ["着", "チャク*, ジャク", "き(る), き(せる), つ(く), つ(ける)", "arrive, wear", "Horns + King + Slide + Eye", "Set4"],
    ["日", "ニチ, ニッ*, ジツ", "ひ, か", "day, sun", "Sun", "Set4"],
    ["物", "ブツ, モツ*", "もの", "thing, object", "Cow + Wing", "Set4"],
    ["営", "エイ*", "いとな(む)", "to conduct, to manage", "Viking + Bathtub", "Set4"],
    ["課", "カ*", "-", "section, lesson", "Say + Fruit", "Set4"],
    ["議", "ギ*", "-", "to discuss", "Say + Righteousness", "Set4"],
    ["械", "カイ*", "-", "mechanism, device", "Tree + Drunkard + Twenty", "Set4"],
    ["協", "キョウ*", "-", "to work together", "Cross + Power", "Set4"],
    ["支", "シ*", "ささ(える)", "support, branch", "Branch", "Set4"],
    ["担", "タン*", "かつ(ぐ), にな(う)", "to carry, to shoulder", "Fingers + Dawn", "Set4"],
    ["報", "ホウ*", "むく(いる)", "to report, to reward", "Happiness + Stamp + Stool", "Set4"],
    ["告", "コク*", "つ(げる)", "to tell, to inform", "Slide + Dirt + Mouth", "Set4"],
    ["募", "ボ*", "つの(る)", "to recruit", "Greenhouse + Power", "Set4"],
    ["輸", "ユ*", "-", "to transport", "Car + Death Star", "Set4"],
    ["絡", "ラク*", "から(む), から(まる)", "connection", "Thread + Kiss", "Set4"],
    ["力", "リョク*, リキ", "ちから", "power, strength", "Power", "Set4"],
    ["最", "サイ*", "もっと(も)", "most, utmost", "Sun + Ear + Stool", "Set4"],
    ["近", "キン*", "ちか(い)", "near, recent", "Scooter + Axe", "Set4"],
]

css = """
.card { font-family: "Hiragino Sans", "Noto Sans JP", "Yu Gothic", sans-serif; text-align: center; font-size: 20px; color: #222; background: #fafafa; }
.kanji { font-size: 96px; line-height: 1.2; margin: 10px 0; }
.ask { font-size: 16px; letter-spacing: 1px; text-transform: uppercase; padding: 4px 12px; border-radius: 4px; display: inline-block; color: #fff; }
.ask.meaning { background: #555; }
.ask.reading { background: #a0f; }
.answer { font-size: 28px; font-weight: bold; margin: 12px 0; }
.label { font-size: 13px; color: #888; text-transform: uppercase; margin-top: 12px; }
.key { color: #a0f; font-weight: bold; }
.rads { margin-top: 14px; padding: 8px; background: #e6f4ff; border-radius: 6px; }
.rads a { color: #0093dd; text-decoration: none; font-weight: bold; }
.nightMode .card, .card.nightMode { color: #eee; background: #2b2b2b; }
.nightMode .rads { background: #1d3340; }
"""

radicals_box = '<div class="rads"><div class="label">WaniKani radicals</div>{{Radicals}}</div>'
readings_box = '<div class="label">On\'yomi</div>{{Onyomi}}<div class="label">Kun\'yomi</div>{{Kunyomi}}'

model = genanki.Model(
    1735550101,
    "Kanji (Meaning + Key Reading) w/ WaniKani",
    fields=[
        {"name": "Kanji"},
        {"name": "Meaning"},
        {"name": "KeyReadings"},
        {"name": "Onyomi"},
        {"name": "Kunyomi"},
        {"name": "Radicals"},
    ],
    templates=[
        {
            "name": "Meaning",
            "qfmt": '<div class="ask meaning">Meaning</div><div class="kanji">{{Kanji}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer">{{Meaning}}</div>' + readings_box + radicals_box,
        },
        {
            "name": "Reading",
            "qfmt": '<div class="ask reading">Reading</div><div class="kanji">{{Kanji}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer key">{{KeyReadings}}</div><div class="label">Meaning</div>{{Meaning}}' + radicals_box,
        },
    ],
    css=css,
)

deck = genanki.Deck(1735550102, "Japanese Class Kanji (WaniKani radicals)")

for row in kanji:
    k = row[0]
    onyomi = row[1]
    kunyomi = row[2]
    meaning = row[3]
    radicals = row[4]
    tags = row[5]

    on_list = []
    kun_list = []
    key_list = []

    if onyomi != "-":
        for r in onyomi.split(","):
            r = r.strip()
            if r.endswith("*"):
                on_list.append('<span class="key">' + r[:-1] + "</span>")
                key_list.append(r[:-1])
            else:
                on_list.append(r)

    if kunyomi != "-":
        for r in kunyomi.split(","):
            r = r.strip()
            if r.endswith("*"):
                kun_list.append('<span class="key">' + r[:-1] + "</span>")
                key_list.append(r[:-1])
            else:
                kun_list.append(r)

    radical_links = []
    for rad in radicals.split("+"):
        rad = rad.strip()
        link = "https://www.wanikani.com/radicals/" + rad.lower().replace(" ", "-")
        radical_links.append('<a href="' + link + '">' + rad + "</a>")

    on_text = ", ".join(on_list)
    if on_text == "":
        on_text = "-"
    kun_text = ", ".join(kun_list)
    if kun_text == "":
        kun_text = "-"
    key_text = ", ".join(key_list)
    if key_text == "":
        key_text = "-"

    note = genanki.Note(
        model=model,
        fields=[k, meaning, key_text, on_text, kun_text, " + ".join(radical_links)],
        tags=tags.split(),
        guid=genanki.guid_for(k),
    )
    deck.add_note(note)

genanki.Package(deck).write_to_file("Japanese Class Kanji.apkg")
print("done:", len(kanji), "kanji")
