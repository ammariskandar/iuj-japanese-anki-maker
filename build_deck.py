import genanki

kanji = [
    ["暑", "ショ", "あつ(い)*", "Hot, Hot Weather", "Sun + Someone", "Set1"],
    ["忙", "ボウ", "いそが(しい)*", "Busy", "Soul + Death", "Set1"],
    ["駅", "エキ*", "-", "Station, Train Station", "Horse + Shrimp", "Set1"],
    ["喜", "キ", "よろこ(ぶ), よろこ(び)*", "Rejoice, Delighted, Pleased", "Drum + Mouth", "Set1"],
    ["願", "ガン", "ねが(う), ねが(い)*", "Request", "Original + Geoduck", "Set1"],
    ["回", "カイ*, エ", "まわ(る), まわ(す)", "Times, Revolve", "Mouth", "Set1"],
    ["勝", "ショウ*", "か(つ)*, まさ(る)", "Win", "Moon + Gladiator + Power", "Set1"],
    ["感", "カン(じる)*", "-", "Feeling", "Slide + Drunkard + Creeper + Heart", "Set1"],
    ["件", "ケン*", "-", "Matter, Affair", "Leader + Cow", "Set1"],
    ["合", "ゴウ, ガッ, カッ", "あ(う), あ(わす), あ(わせる), あい*", "Suit, Fit, Join", "Suit", "Set1"],
    ["末", "マツ*, バツ", "すえ", "End", "Jet", "Set1"],
    ["張", "チョウ*", "は(る)", "Stretch", "Bow + Long", "Set1"],
    ["選", "セン*", "えら(ぶ)*", "Choose", "Scooter + Oneself + Together", "Set1 Set4"],
    ["村", "ソン", "むら*", "Village", "Tree + Measurement", "Set1"],
    ["化", "カ*, ケ", "ば(ける), ば(かす)", "Change", "Leader + Spoon", "Set1"],
    ["負", "フ", "ま(ける)*, ま(かす), お(う)", "Lose", "Prison + Shellfish", "Set1"],
    ["迎", "ゲイ", "むか(える)*", "Welcome", "Scooter + Cat Pirate", "Set1"],
    ["優", "ユウ*", "やさ(しい), すぐ(れる)", "Superior, Gentle", "Leader + Hundred + Forehead + Heart + Winter", "Set1"],
    ["弱", "ジャク", "よわ(い)*, よわ(る), よわ(まる), よわ(める)", "Weak", "Bow + Ice", "Set1"],
    ["若", "ジャク, ニャク", "わか(い)*, も(しくは)", "Young", "Flowers + Right", "Set1"],
    ["場", "ジョウ*", "ば", "Location, Place", "Dirt + Easy", "Set1"],
    ["手", "シュ*", "て, た", "Hand", "Hand", "Set1"],
    ["対", "タイ*, ツイ", "-", "Versus, Opposite", "Writing + Measurement", "Set1"],
    ["危", "キ", "あぶ(ない)*, あや(うい), あや(ぶむ)", "Dangerous", "Prison + Cliff + Snake", "Set1"],
    ["石", "セキ, シャク, コク", "いし*", "Stone", "Stone", "Set1"],
    ["客", "キャク*, カク", "-", "Guest, Customer", "Roof + Winter + Mouth", "Set1"],
    ["決", "ケツ", "き(める)*, き(まる)", "Decide, Decision", "Tsunami + Person + Hook", "Set1"],
    ["給", "キュウ*", "-", "Salary", "Thread + Suit", "Set1"],
    ["公", "コウ*", "おおやけ", "Public", "Fins + Private", "Set1"],
    ["園", "エン*", "その", "Garden, Park", "Mouth + Zombie", "Set1"],
    ["交", "コウ*", "まじ(わる), まじ(える), ま(じる), ま(ざる), ま(ぜる), か(う), か(わす)", "Mix, Mingle", "Lid + Father", "Set1"],
    ["静", "セイ, ジョウ", "しず, しず(か)*, しず(まる), しず(める)", "Quiet", "Blue + Conflict", "Set1"],
    ["然", "ゼン*, ネン", "-", "Nature", "Moon + Dog + Boil", "Set1"],
    ["駐", "チュウ*", "-", "Resident", "Horse + Master", "Set1"],
    ["勤", "キン*, ゴン", "つと(める)*, つと(まる)", "Work", "Boot + Power", "Set1"],
    ["遠", "エン, オン", "とお(い)*", "Far", "Scooter + Zombie", "Set1"],
    ["庭", "テイ*", "にわ*", "Garden", "Canopy + Yoga + King", "Set1 Set2"],
    ["便", "ベン*, ビン*", "たよ(り)", "Convenience, Convenient", "Leader + Ground + Rice Paddy + Treasure", "Set1 Set4"],
    ["利", "リ*", "き(く)", "Profit, Benefit, Advantage", "Grain + Knife", "Set1"],
    ["菜", "サイ*", "な", "Vegetable", "Flowers + Cleat + Tree", "Set1"],
    ["賃", "チン*", "-", "Rent", "Leader + King + Shellfish", "Set1"],
    ["招", "ショウ*", "まね(く)", "Beckon", "Fingers + Call", "Set1"],
    ["待", "タイ*", "ま(つ)*", "Wait", "Loiter + Temple", "Set1 Set3"],
    ["自", "ジ, シ*", "みずか(ら)", "Self", "Self", "Set1"],
    ["家", "カ, ケ", "いえ, や*", "House, Home", "Roof + Pig", "Set1"],
    ["番", "バン*", "-", "Number In A Series, Turn, Ordinal Number", "Sickle + Rice Paddy", "Set2"],
    ["菓", "カ, かし*", "-", "Cake", "Flowers + Fruit", "Set2"],
    ["米", "ベイ, マイ", "こめ*", "Rice, America", "Rice", "Set2"],
    ["軽", "ケイ", "かる(い)*, かろ(やか)", "Lightweight, Light, Light Weight", "Car + Tombstone", "Set2"],
    ["果", "カ", "は(たす), は(てる), は(て), くだ*", "Fruit", "Fruit", "Set2"],
    ["健", "ケン*", "すこ(やか)", "Healthy", "Leader + Yoga + Brush", "Set2"],
    ["康", "コウ*", "-", "Ease, Peace", "Canopy + Brush + Water", "Set2"],
    ["材", "ザイ*", "-", "Lumber, Material, Timber", "Tree + Genius", "Set2"],
    ["信", "シン*", "-", "Believe, Trust", "Leader + Say", "Set2"],
    ["調", "チョウ*", "しら(べる), ととの(う), ととの(える)", "Investigate, Tone", "Say + Circumference", "Set2"],
    ["妻", "サイ", "つま*", "Wife", "Ground + Brush + Woman", "Set2"],
    ["定", "テイ*, ジョウ", "さだ(める), さだ(まる), さだ(か)", "Determine", "Roof + Correct", "Set2"],
    ["苦", "ク", "くる(しい), くる(しむ), くる(しめる), にが(い)*, にが(る)", "Suffering", "Flowers + Old", "Set2"],
    ["量", "リョウ*", "はか(る)", "Quantity, Amount", "Dawn + Village", "Set2"],
    ["和", "ワ*, オ", "やわ(らぐ), やわ(らげる), なご(む), なご(やか)", "Peace, Japanese Style", "Grain + Mouth", "Set2"],
    ["子", "シ*, ス", "こ", "Child, Kid", "Child", "Set2"],
    ["朝", "チョウ*", "あさ", "Morning", "Cross + Sun + Moon", "Set2"],
    ["昼", "チュウ*", "ひる", "Noon", "Shrimp + Sun + Ground", "Set2"],
    ["魚", "ギョ", "うお, さかな, ざかな*", "Fish", "Fish", "Set2"],
    ["受", "ジュ", "う(ける)*, う(かる)", "Accept, Receive", "Cleat + Forehead + Stool", "Set2"],
    ["形", "ケイ*, ギョウ", "かた, かたち*", "Shape, Form, Appearance", "Lantern + Hair", "Set2"],
    ["機", "キ*", "はた", "Machine", "Tree + Poop + Drunkard + Person", "Set2"],
    ["科", "カ*", "-", "Course, Science, Department", "Grain + Ladle", "Set2"],
    ["計", "ケイ*", "はか(る), はか(らう)", "Measure, Measurement", "Say + Cross", "Set2"],
    ["参", "サン*", "まい(る)", "Participate", "Private + Big + Hair", "Set2"],
    ["加", "カ*", "くわ(える), くわ(わる)", "Add", "Power + Mouth", "Set2"],
    ["初", "ショ*", "はじ(め), はじ(めて), はつ, うい, そ(める)", "First", "Outfit + Sword", "Set2"],
    ["級", "キュウ*", "-", "Level, Grade, Rank", "Thread + Escalator", "Set2"],
    ["成", "セイ*, ジョウ", "な(る), な(す)", "Become", "Prison + Drunkard", "Set2"],
    ["績", "セキ*", "-", "Exploits", "Thread + Blame", "Set2"],
    ["法", "ホウ*, ポウ*, ハッ, ホッ", "-", "Method, Law", "Tsunami + Past", "Set2"],
    ["難", "ナン", "かた(い), むずか(しい)*", "Difficult", "Chinese + Turkey", "Set2"],
    ["画", "ガ, カク*", "-", "Drawing, Picture, Painting", "Leaf + Rice Paddy + Box", "Set2"],
    ["通", "ツウ(じる)*, ツ", "とお(る), とお(す), かよ(う)", "Pass Through", "Scooter + Mama + Task", "Set2"],
    ["母", "ボ*", "はは", "Mother, Mom, Mum", "Sun + Drop", "Set2"],
    ["学", "ガク", "まな(ぶ)*", "Study, Learn, Learning", "Viking + Child", "Set2"],
    ["中", "チュウ*", "なか", "Middle, In, Inside, Center", "Middle", "Set2"],
    ["上", "ジョウ*, ショウ", "うえ, うわ, かみ, あ(げる), あ(がる), のぼ(る), のぼ(せる), のぼ(す)", "Above, Up, Over", "Toe + Ground", "Set2"],
    ["相", "ソウ*, ショウ", "あい*", "Mutual", "Tree + Eye", "Set2 Set3"],
    ["妹", "マイ", "いもうと*", "Younger Sister, Little Sister", "Woman + Jet", "Set2"],
    ["祝", "シュク, シュウ", "いわ(う)*", "Celebrate", "Spirit + Older Brother", "Set2"],
    ["価", "カ*", "あたい", "Value", "Leader + Helicopter", "Set2"],
    ["値", "チ", "ね*, あたい", "Value, Price", "Leader + Fix", "Set2"],
    ["観", "カン*", "-", "View", "Arrow + Turkey + See", "Set2"],
    ["銀", "ギン*", "-", "Silver", "Gold + Root", "Set2"],
    ["式", "シキ*", "-", "Ritual, Ceremony, Equation", "Ceremony + Construction", "Set2"],
    ["幸", "コウ", "さいわ(い), さち, しあわ(せ)*", "Happiness", "Lid + Spicy", "Set2"],
    ["席", "セキ*", "-", "Seat", "Yurt + Towel", "Set2"],
    ["準", "ジュン*", "-", "Standard", "Tsunami + Turkey + Cross", "Set3"],
    ["備", "ビ*", "そな(える), そな(わる)", "Provide, Equip", "Leader + Flowers + Cliff + Task", "Set3"],
    ["紹", "ショウ*", "-", "Introduce", "Thread + Call", "Set3"],
    ["介", "カイ*", "-", "Jammed In", "Jammed In", "Set3"],
    ["状", "ジョウ*", "-", "Condition", "Icicle + Dog", "Set3"],
    ["性", "セイ*, ショウ", "-", "Gender, Nature, Sex", "Soul + Life", "Set3"],
    ["祭", "サイ", "まつ(る), まつ(り)*", "Festival", "Tent + Jackhammer", "Set3"],
    ["森", "シン", "もり*", "Forest, Woods", "Tree", "Set3"],
    ["由", "ユ, ユウ*, ユイ", "よし", "Reason", "Cross + Mouth", "Set3"],
    ["練", "レン*", "ね(る)", "Practice", "Thread + East", "Set3"],
    ["出", "シュツ*, シュ*, スイ", "で(る), だ(す)", "Exit", "Mountain", "Set3 Set4"],
    ["女", "ジョ*, ニョ, ニョウ", "おんな, め", "Woman", "Woman", "Set3"],
    ["男", "ダン*, ナン", "おとこ", "Man", "Rice Paddy + Power", "Set3"],
    ["代", "ダイ*, タイ", "か(わる), か(える), よ, しろ", "Substitute, Replace, Period, Age", "Leader + Ceremony", "Set3"],
    ["酒", "シュ", "さけ*, さか", "Alcohol", "Tsunami + Alcohol", "Set3"],
    ["夫", "フ, フウ", "おっと*", "Husband", "Husband", "Set3"],
    ["答", "トウ", "こた(える)*, こた(え)", "Answer, Response, Reply", "Bamboo + Suit", "Set3"],
    ["職", "ショク*", "-", "Employment", "Ear + Sound + Drunkard", "Set3"],
    ["配", "ハイ*, パイ*", "くば(る)", "Distribute", "Alcohol + Oneself", "Set3"],
    ["座", "ザ", "すわ(る)*", "Sit, Seat", "Canopy + Person + Dirt", "Set3"],
    ["談", "ダン*", "-", "Discuss", "Say + Fire", "Set3"],
    ["関", "カン*", "せき, かか(わる)", "Related, Connected", "Gate + Horns + Heaven", "Set3"],
    ["係", "ケイ*", "かか(る), かかり", "Connection", "Leader + Ground + Thread", "Set3"],
    ["例", "レイ*", "たと(える)", "Example", "Leader + Yakuza + Knife", "Set3"],
    ["愛", "アイ*", "-", "Love", "Cleat + Forehead + Heart + Winter", "Set3"],
    ["今", "コン*, キン", "いま", "Now", "Now", "Set3"],
    ["後", "ゴ*, コウ", "のち, うし(ろ), あと, おく(れる)", "Behind, After, Back, Rear", "Loiter + Poop + Winter", "Set3"],
    ["親", "シン*", "おや, した(しい), した(しむ)", "Parent", "Stand + Tree + See", "Set3"],
    ["友", "ユウ*", "とも", "Friend", "Narwhal + Stool", "Set3"],
    ["間", "カン, ケン, ゲン*", "あいだ, ま", "Interval, Interval Of Time, Time Interval", "Gate + Sun", "Set3"],
    ["恋", "レン*", "こ(う), こい, こい(しい)", "Romance", "Red + Heart", "Set3"],
    ["付", "フ", "つ(ける), つ(く), つけ*", "Attach", "Leader + Measurement", "Set3"],
    ["送", "ソウ", "おく(る)*, おく(り)*", "Send", "Scooter + Horns + Heaven", "Set3 Set4"],
    ["航", "コウ*", "-", "Navigation", "Boat + Lid + Table", "Set3"],
    ["号", "ゴウ*", "-", "Number", "Mouth + Ground + Prison", "Set3"],
    ["説", "セツ*, ゼイ", "と(く)", "Theory", "Say + Guard", "Set3"],
    ["助", "ジョ", "たす(ける)*, たす(かる), すけ", "Help", "Top Hat + Power", "Set3"],
    ["続", "ゾク", "つづ(く), つづ(ける), つづ(き)*", "Continue", "Thread + Sell", "Set3"],
    ["到", "トウ*", "-", "Arrival", "Mole + Knife", "Set3"],
    ["記", "キ*", "しる(す)", "Write Down, Record", "Say + Oneself", "Set3"],
    ["荷", "カ", "に*", "Luggage", "Flowers + Leader + Lip Ring", "Set3"],
    ["飛", "ヒ*", "と(ぶ), と(ばす)", "Fly", "Fly", "Set3"],
    ["変", "ヘン*", "か(わる), か(える)", "Change, Strange", "Red + Winter", "Set3"],
    ["更", "コウ*", "さら, ふ(ける), ふ(かす)", "Again, Renew", "Ground + Rice Paddy + Treasure", "Set3"],
    ["予", "ヨ*", "あらかじ(め)", "Beforehand", "Mama + Street", "Set3"],
    ["用", "ヨウ*", "もち(いる)", "Task, Use", "Task", "Set3"],
    ["歴", "レキ*", "-", "Continuation", "Cliff + Tree + Stop", "Set3"],
    ["史", "シ*", "-", "History", "History", "Set3"],
    ["忘", "ボウ", "わす(れる), わす(れ)*", "Forget", "Death + Heart", "Set3"],
    ["開", "カイ*", "ひら(く), ひら(ける), あ(く), あ(ける)", "Open", "Gate + Lantern", "Set3"],
    ["始", "シ*", "はじ(める), はじ(まる)", "Begin, Start", "Woman + Machine", "Set3"],
    ["帰", "キ*", "かえ(る), かえ(す)", "Return, Return Home", "Knife + Wolverine + Forehead + Towel", "Set3"],
    ["発", "ハツ, ホツ, パツ*", "-", "Departure", "Tent + Lantern", "Set3"],
    ["明", "メイ*, ミョウ", "あ(かり), あか(るい), あか(るむ), あか(らむ), あき(らか), あ(ける), あ(く), あ(くる), あ(かす)", "Bright", "Sun + Moon", "Set4"],
    ["着", "チャク*, ジャク", "き(る), き(せる), つ(く), つ(ける)", "Wear, Arrive", "Horns + King + Slide + Eye", "Set4"],
    ["日", "ニチ, ニッ*, ジツ", "ひ, か", "Sun, Day", "Sun", "Set4"],
    ["物", "ブツ, モツ*", "もの", "Thing", "Cow + Wing", "Set4"],
    ["営", "エイ*", "いとな(む)", "Manage", "Viking + Bathtub", "Set4"],
    ["課", "カ*", "-", "Section", "Say + Fruit", "Set4"],
    ["議", "ギ*", "-", "Deliberation, Discussion", "Say + Righteousness", "Set4"],
    ["械", "カイ*", "-", "Contraption", "Tree + Drunkard + Twenty", "Set4"],
    ["協", "キョウ*", "-", "Cooperation", "Cross + Power", "Set4"],
    ["支", "シ*", "ささ(える)", "Support, Branch", "Branch", "Set4"],
    ["担", "タン*", "かつ(ぐ), にな(う)", "Carry, Bear", "Fingers + Dawn", "Set4"],
    ["報", "ホウ*", "むく(いる)", "News, Report", "Happiness + Stamp + Stool", "Set4"],
    ["告", "コク*", "つ(げる)", "Announce", "Slide + Dirt + Mouth", "Set4"],
    ["募", "ボ*", "つの(る)", "Recruit", "Greenhouse + Power", "Set4"],
    ["輸", "ユ*", "-", "Transport", "Car + Death Star", "Set4"],
    ["絡", "ラク*", "から(む), から(まる)", "Entangle, Coil Around, Entwine", "Thread + Kiss", "Set4"],
    ["力", "リョク*, リキ", "ちから", "Power, Strength", "Power", "Set4"],
    ["最", "サイ*", "もっと(も)", "Most", "Sun + Ear + Stool", "Set4"],
    ["近", "キン*", "ちか(い)", "Near, Close", "Scooter + Axe", "Set4"],
]

words = [
    ["暑い", "あつい", "hot (in reference to weather), warm", "single"],
    ["忙しい", "いそがしい", "busy (people, days)", "single"],
    ["駅", "えき", "station", "single"],
    ["喜び", "よろこび", "joy, pleasure, rejoicing", "single"],
    ["大喜び", "おおよろこび", "great joy, delight", "marugoto"],
    ["喜ぶ", "よろこぶ", "to be glad, to be pleased", "marugoto"],
    ["願い", "ねがい", "desire, wish, request", "single"],
    ["回復", "かいふく", "recovery (from illness), rehabilitation", "B"],
    ["勝つ", "かつ", "to win", "single marugoto"],
    ["感覚", "かんかく", "sense, sensation", "B"],
    ["感謝", "かんしゃ", "thanks, gratitude", "B"],
    ["感心", "かんしん", "admiration", "B"],
    ["感動", "かんどう", "being deeply moved, excitement", "B marugoto"],
    ["感じる", "かんじる", "to feel, to sense", "marugoto"],
    ["事件", "じけん", "event, affair, incident", "B"],
    ["件名", "けんめい", "subject (of an email)", "marugoto"],
    ["試合", "しあい", "match, game, competition", "B"],
    ["具合", "ぐあい", "condition, state, health", "B"],
    ["割合", "わりあい", "rate, ratio, percentage", "B"],
    ["知り合い", "しりあい", "acquaintance", "B marugoto"],
    ["合図", "あいず", "sign, signal", "B"],
    ["組合", "くみあい", "association, union", "B"],
    ["合う", "あう", "to fit, to suit, to match", "marugoto"],
    ["口に合う", "くちにあう", "to suit one's taste", "marugoto"],
    ["知り合う", "しりあう", "to get to know, to become acquainted", "marugoto"],
    ["話し合う", "はなしあう", "to discuss, to talk together", "marugoto"],
    ["週末", "しゅうまつ", "weekend", "picked"],
    ["主張", "しゅちょう", "claim, insistence, assertion", "B"],
    ["選ぶ", "えらぶ", "to choose; to select", "single"],
    ["選考", "せんこう", "selection, screening", "B"],
    ["村", "むら", "village", "single"],
    ["文化", "ぶんか", "culture", "B"],
    ["負ける", "まける", "to lose (a game) (v.i.), to be defeated", "single marugoto"],
    ["迎える", "むかえる", "to welcome; to meet; to greet", "single"],
    ["優勝", "ゆうしょう", "overall victory, championship", "A marugoto"],
    ["弱い", "よわい", "weak", "single marugoto"],
    ["若い", "わかい", "young", "single"],
    ["会場", "かいじょう", "venue, meeting place", "B"],
    ["工場", "こうじょう", "factory", "B"],
    ["入場", "にゅうじょう", "entrance, admission, entering", "B"],
    ["試合場", "しあいじょう", "match venue, stadium", "marugoto"],
    ["選手", "せんしゅ", "player selected for a team (usually athletic)", "A marugoto"],
    ["運転手", "うんてんしゅ", "driver (by occupation)", "B"],
    ["手術", "しゅじゅつ", "surgical operation", "B"],
    ["手段", "しゅだん", "means, way, measure", "B"],
    ["歌手", "かしゅ", "singer", "B"],
    ["手紙", "てがみ", "letter", "marugoto"],
    ["反対", "はんたい", "oppose, opposition, resistance", "B"],
    ["対", "たい", "versus (e.g. 3対1)", "marugoto"],
    ["危ない", "あぶない", "dangerous, critical", "single marugoto"],
    ["石", "いし", "stone", "single"],
    ["乗客", "じょうきゃく", "passenger", "B"],
    ["お客様", "おきゃくさま", "guest, customer (polite)", "marugoto"],
    ["決める", "きめる", "to decide (v.t.)", "single marugoto"],
    ["給料", "きゅうりょう", "salary, wages", "B marugoto"],
    ["供給", "きょうきゅう", "supply, provision", "B"],
    ["公務員", "こうむいん", "government worker, public servant", "B"],
    ["公正", "こうせい", "justice, fairness, impartiality", "B"],
    ["公平", "こうへい", "fairness, impartial, justice", "B"],
    ["公園", "こうえん", "a park", "C"],
    ["交差点", "こうさてん", "intersection", "B"],
    ["外交", "がいこう", "diplomacy", "B"],
    ["交換", "こうかん", "exchange, swap", "B"],
    ["交際", "こうさい", "friendship, association, acquaintance", "B"],
    ["静か", "しずか", "quiet, calm", "single marugoto"],
    ["全然", "ぜんぜん", "not at all; wholly, entirely", "B"],
    ["当然", "とうぜん", "obvious; natural", "B"],
    ["駐車場", "ちゅうしゃじょう", "parking lot", "A marugoto"],
    ["駐車", "ちゅうしゃ", "parking (e.g., car)", "B"],
    ["勤める", "つとめる", "to work (for)", "single"],
    ["遠い", "とおい", "far (away), distant", "single"],
    ["庭", "にわ", "garden", "single marugoto"],
    ["家庭", "かてい", "home, household", "picked marugoto"],
    ["郵便局", "ゆうびんきょく", "post office", "B"],
    ["不便", "ふべん", "inconvenience", "B marugoto"],
    ["郵便", "ゆうびん", "mail, postal service", "B"],
    ["便", "びん", "flight (e.g. 123便)", "marugoto"],
    ["便利", "べんり", "convenient, handy", "C"],
    ["有利", "ゆうり", "advantageous, better", "B"],
    ["利口", "りこう", "clever, shrewd, bright", "B"],
    ["不利", "ふり", "disadvantage, drawback", "B"],
    ["野菜", "やさい", "vegetable", "B"],
    ["待つ", "まつ", "to wait", "single marugoto"],
    ["招待", "しょうたいする", "invitation", "C marugoto"],
    ["自然", "しぜん", "nature, spontaneous", "A marugoto"],
    ["自転車", "じてんしゃ", "bicycle", "B"],
    ["自動車", "じどうしゃ", "automobile", "B"],
    ["自分", "じぶん", "oneself", "marugoto"],
    ["家賃", "やちん", "rent", "C marugoto"],
    ["大家", "おおや", "landlord", "B"],
    ["家事", "かじ", "housework", "marugoto"],
    ["交番", "こうばん", "police box", "A"],
    ["一番", "いちばん", "best (most), first, number one", "B"],
    ["番組", "ばんぐみ", "broadcast program", "B"],
    ["番目", "ばんめ", "-th (ordinal, e.g. 2番目)", "marugoto"],
    ["米", "こめ", "uncooked rice", "single marugoto"],
    ["軽い", "かるい", "light, non-serious, minor", "single marugoto"],
    ["果物", "くだもの", "fruit", "picked"],
    ["健康", "けんこう", "health(y)", "C marugoto"],
    ["材料", "ざいりょう", "ingredients, material", "B marugoto"],
    ["信頼", "しんらい", "reliance, trust, confidence", "B marugoto"],
    ["強調", "きょうちょう", "emphasis, stress, stressed point", "B"],
    ["調べる", "しらべる", "to look up, to investigate", "marugoto"],
    ["妻", "つま", "wife (humble)", "single"],
    ["安定", "あんてい", "stability, equilibrium", "B"],
    ["仮定", "かてい", "assumption, supposition, hypothesis", "B"],
    ["定食", "ていしょく", "set meal", "marugoto"],
    ["苦い", "にがい", "bitter", "single"],
    ["苦手", "にがて", "poor at, weak in, dislike", "marugoto"],
    ["量", "りょう", "quantity, amount", "single marugoto"],
    ["平和", "へいわ", "peace", "B"],
    ["和食", "わしょく", "Japanese food", "marugoto"],
    ["お菓子", "おかし", "confections, sweets, snack", "single"],
    ["調子", "ちょうし", "condition, state, tune, tone", "C marugoto"],
    ["帽子", "ぼうし", "hat; cap", "B"],
    ["電子", "でんし", "electron; electronic", "B"],
    ["朝食", "ちょうしょく", "breakfast", "picked marugoto"],
    ["昼食", "ちゅうしょく", "lunch (same as 昼ご飯 (ひるごはん))", "B marugoto"],
    ["焼き魚", "やきざかな", "grilled fish", "picked marugoto"],
    ["受け取る", "うけとる", "to receive, to get, to accept", "B marugoto"],
    ["受ける", "うける", "to receive, to take (a test, class)", "marugoto"],
    ["形", "かたち", "shape, form", "single"],
    ["形式", "けいしき", "form, format", "picked"],
    ["機会", "きかい", "chance, opportunity", "B marugoto"],
    ["機嫌", "きげん", "humor, temper, mood", "B"],
    ["機構", "きこう", "mechanism, organization", "B"],
    ["有機", "ゆうき", "organic", "B"],
    ["科目", "かもく", "(school) subject, curriculum, course", "B"],
    ["教科書", "きょうかしょ", "textbook", "B"],
    ["時計", "とけい", "a watch; a clock", "B"],
    ["会計", "かいけい", "account, finance", "B"],
    ["参考", "さんこう", "reference, consultation", "B"],
    ["参加", "さんか", "participation", "C marugoto"],
    ["加味", "かみ", "seasoning, flavoring", "B"],
    ["増加", "ぞうか", "increase, addition", "B"],
    ["初めて", "はじめて", "for the first time", "marugoto"],
    ["初級", "しょきゅう", "elementary level", "C marugoto"],
    ["成人", "せいじん", "adult", "B"],
    ["成長", "せいちょう", "growth", "B"],
    ["構成", "こうせい", "organization, composition", "B"],
    ["成年", "せいねん", "majority, adult age", "B"],
    ["成績", "せいせき", "grade (i.e., on a test), academic record", "C marugoto"],
    ["文法", "ぶんぽう", "grammar", "B marugoto"],
    ["法律", "ほうりつ", "law", "B"],
    ["作法", "さほう", "manners, etiquette, propriety", "B"],
    ["方法", "ほうほう", "method, means, technique", "B marugoto"],
    ["難しい", "むずかしい", "difficult", "single"],
    ["計画", "けいかくする", "plan, project, schedule", "A marugoto"],
    ["企画", "きかく", "planning, project", "marugoto"],
    ["交通", "こうつう", "traffic, transportation", "A marugoto"],
    ["通勤", "つうきん", "commuting to work", "A marugoto"],
    ["通信", "つうしん", "correspondence, communications", "A"],
    ["普通", "ふつう", "common; usual", "B"],
    ["通過", "つうか", "passage through, passing", "B"],
    ["通行", "つうこう", "passage, passing", "B"],
    ["通訳", "つうやく", "interpretation; interpreter", "B marugoto"],
    ["不通", "ふつう", "blockade, interruption, stoppage", "B"],
    ["通う", "かよう", "to commute, to attend regularly", "marugoto"],
    ["通じる", "つうじる", "to be understood, to get through", "marugoto"],
    ["祖母", "そぼ", "grandmother", "B"],
    ["母語", "ぼご", "mother tongue", "marugoto"],
    ["学ぶ", "まなぶ", "to learn; to study", "single marugoto"],
    ["小学生", "しょうがくせい", "elementary school student", "marugoto"],
    ["小学校", "しょうがっこう", "elementary school", "marugoto"],
    ["途中", "とちゅう", "on the way, midway", "B marugoto"],
    ["集中", "しゅうちゅう", "concentration, focusing the mind", "B"],
    ["夢中", "むちゅう", "crush, crazy, be hooked on", "B"],
    ["中古", "ちゅうこ", "used, second-hand", "B"],
    ["中止", "ちゅうし", "suspension, stoppage, discontinuance", "B"],
    ["中心", "ちゅうしん", "center, core", "B"],
    ["熱中", "ねっちゅう", "enthusiasm, zeal, mania", "B"],
    ["中級", "ちゅうきゅう", "intermediate level", "marugoto"],
    ["中", "ちゅう", "during, in the middle of (e.g. 会議中)", "marugoto"],
    ["屋上", "おくじょう", "rooftop", "B"],
    ["以上", "いじょう", "more than; this is all", "B marugoto"],
    ["上達", "じょうたつ", "improvement, advance", "B"],
    ["上級", "じょうきゅう", "advanced level", "marugoto"],
    ["上司", "じょうし", "boss, superior", "marugoto"],
    ["相手", "あいて", "partner, opponent, other party", "picked marugoto"],
    ["相当", "そうとう", "considerably, fairly; worth ~", "B"],
    ["妹", "いもうと", "younger sister (humble)", "single"],
    ["祝う", "いわう", "to congratulate, to celebrate", "single marugoto"],
    ["価格", "かかく", "price, value", "B"],
    ["高価", "こうか", "high price", "B"],
    ["値段", "ねだん", "price", "B"],
    ["観客", "かんきゃく", "audience, spectator(s)", "A"],
    ["観光", "かんこう", "sightseeing", "B"],
    ["観察", "かんさつ", "observation, survey", "B"],
    ["価値観", "かちかん", "sense of values", "marugoto"],
    ["銀行", "ぎんこう", "bank", "B"],
    ["正式", "せいしき", "official, formal", "B"],
    ["結婚式", "けっこんしき", "wedding ceremony", "marugoto"],
    ["幸せ", "しあわせ", "happiness, blessing", "single marugoto"],
    ["水準", "すいじゅん", "level, standard", "B"],
    ["準備", "じゅんびする", "prepare", "C marugoto"],
    ["紹介", "しょうかい", "an introduction", "C marugoto"],
    ["招待状", "しょうたいじょう", "invitation (card)", "picked marugoto"],
    ["性格", "せいかく", "character, personality", "B"],
    ["性質", "せいしつ", "nature, property, disposition", "B"],
    ["祭り", "まつり", "festival", "single marugoto"],
    ["森", "もり", "forest", "single"],
    ["理由", "りゆう", "reason", "B marugoto"],
    ["練習", "れんしゅう (する)", "(to) practice", "B"],
    ["出席", "しゅっせきする", "attendance", "A marugoto"],
    ["出場", "しゅつじょう", "participation", "A"],
    ["外出", "がいしゅつ", "outing, going out", "B"],
    ["出張", "しゅっちょう", "business trip", "picked marugoto"],
    ["出る", "でる", "to go out, to appear, to attend", "marugoto"],
    ["出来事", "できごと", "incident, event", "marugoto"],
    ["思い出す", "おもいだす", "to recall, to remember", "marugoto"],
    ["女性", "じょせい", "woman", "C marugoto"],
    ["女子", "じょし", "woman, girl", "A"],
    ["女優", "じょゆう", "actress", "A"],
    ["彼女", "かのじょ", "girlfriend; she", "B"],
    ["少女", "しょうじょ", "young girl", "B"],
    ["男性", "だんせい", "man; male", "A marugoto"],
    ["男子", "だんし", "young man", "A"],
    ["時代", "じだい", "age, period, epoch, era", "B"],
    ["代金", "だいきん", "price, cost", "B"],
    ["代表", "だいひょう", "representative, delegation", "B"],
    ["代理", "だいり", "representation, proxy, deputy", "B"],
    ["年代", "ねんだい", "age, era, period", "B"],
    ["代", "だい", "generation, age range (e.g. 20代)", "marugoto"],
    ["酒", "さけ", "alcohol, sake", "single"],
    ["夫", "おっと", "husband", "single marugoto"],
    ["答える", "こたえる", "to answer, to reply", "single"],
    ["職業", "しょくぎょう", "occupation, business", "B"],
    ["退職", "たいしょく", "retirement, resignation", "marugoto"],
    ["職場", "しょくば", "workplace", "marugoto"],
    ["就職", "しゅうしょく", "finding employment", "marugoto"],
    ["心配", "しんぱいする", "worry, concern", "B"],
    ["配達", "はいたつ", "delivery, distribution", "B"],
    ["座る", "すわる", "to sit", "single"],
    ["相談", "そうだんする", "consultation", "A marugoto"],
    ["機関", "きかん", "engine; institution, organization", "A"],
    ["玄関", "げんかん", "entrance (to a house or a building)", "B"],
    ["関心", "かんしん", "concern, interest", "B"],
    ["関連", "かんれん", "relation, connection, relevance", "B"],
    ["関係", "かんけい", "relation(ship), connection", "C marugoto"],
    ["例外", "れいがい", "exception", "B"],
    ["愛", "あい", "love", "single"],
    ["今回", "こんかい", "now, this time, lately", "A"],
    ["今月", "こんげつ", "this month", "B"],
    ["今週", "こんしゅう", "this week", "B"],
    ["今晩", "こんばん", "tonight, this evening", "B"],
    ["今度", "こんど", "now, this time, near future, one of these days", "B"],
    ["今夜", "こんや", "this evening, tonight", "B"],
    ["今後", "こんご", "from now on, hereafter", "C"],
    ["午後", "ごご", "afternoon, P.M.", "B"],
    ["両親", "りょうしん", "parents (lit., both parents)", "B"],
    ["親切", "しんせつ", "kindness", "B"],
    ["親友", "しんゆう", "close friend, buddy", "C"],
    ["友好", "ゆうこう", "friendship", "B"],
    ["友人", "ゆうじん", "friend (formal)", "B"],
    ["人間", "にんげん", "human being, person", "B"],
    ["人間関係", "にんげんかんけい", "human relationships", "marugoto"],
    ["恋愛", "れんあい", "love, romance", "picked marugoto"],
    ["恋人", "こいびと", "lover, boyfriend, girlfriend", "marugoto"],
    ["受付", "うけつけ", "reception(ist) desk", "A"],
    ["付き合う", "つきあう", "to associate with, to go out with", "marugoto"],
    ["見送り", "みおくり", "seeing one off", "B"],
    ["航空", "こうくう", "aviation, flying", "B marugoto"],
    ["航海", "こうかい", "sail, voyage", "B"],
    ["番号", "ばんごう", "number, series of digits", "A"],
    ["信号", "しんごう", "traffic lights, signal, semaphore", "A"],
    ["小説", "しょうせつ", "novel", "B marugoto"],
    ["助ける", "たすける", "to help (v.t.), to save, to rescue", "single marugoto"],
    ["続き", "つづき", "sequel, continuation", "single"],
    ["続く", "つづく", "to continue", "marugoto"],
    ["手続き", "てつづき", "procedure, formalities", "marugoto"],
    ["記号", "きごう", "symbol, code", "C"],
    ["暗記", "あんき", "memorization, learning by heart", "B"],
    ["記事", "きじ", "article, news story", "B"],
    ["記者", "きしゃ", "reporter", "B"],
    ["記入", "きにゅう", "entry, filling in of forms", "B"],
    ["記念", "きねん", "commemoration, memory", "B"],
    ["飛行機", "ひこうき", "airplane", "A"],
    ["飛行場", "ひこうじょう", "airport", "A"],
    ["飛行", "ひこう", "aviation, flight", "B"],
    ["飛ぶ", "とぶ", "to fly", "marugoto"],
    ["変化", "へんか", "change, variation, shift", "A"],
    ["大変", "たいへん", "very; difficult, hard", "B"],
    ["変える", "かえる", "to change (something)", "marugoto"],
    ["変更", "へんこう", "change, modification, alteration", "C marugoto"],
    ["予定", "よてい", "plans, arrangement, schedule", "A marugoto"],
    ["予習", "よしゅう", "preparation of lessons (for class)", "B"],
    ["予約", "よやく", "reservation", "B"],
    ["利用", "りよう", "use, utilization", "A marugoto"],
    ["信用", "しんよう", "confidence, dependence", "A"],
    ["用事", "ようじ", "business to take care of; tasks; errands", "B"],
    ["用意", "ようい", "preparation", "B"],
    ["使用", "しよう", "use (same as 使うこと (つかうこと)), application", "B"],
    ["引用", "いんよう", "quotation, citation", "B"],
    ["活用", "かつよう", "conjugation; practical use", "B"],
    ["用心", "ようじん", "care, precaution, caution", "B"],
    ["適用", "てきよう", "applying", "B"],
    ["私用", "しよう", "personal use, private business", "B"],
    ["歴史", "れきし", "history", "C"],
    ["女史", "じょし", "Ms.", "A"],
    ["忘れ物", "わすれもの", "lost article, something forgotten", "picked marugoto"],
    ["開始", "かいし", "start, commencement, beginning", "C marugoto"],
    ["始め", "はじめ", "beginning, start", "marugoto"],
    ["始める", "はじめる", "to begin, to start", "marugoto"],
    ["帰宅", "きたく", "returning home", "B"],
    ["帰って来る", "かえってくる", "to come back, to return", "marugoto"],
    ["帰国", "きこく", "returning to one's country", "marugoto"],
    ["出発", "しゅっぱつする", "departure", "A marugoto"],
    ["説明", "せつめい", "explanation", "A"],
    ["明確", "めいかく", "clear, definite", "B"],
    ["文明", "ぶんめい", "civilization", "B"],
    ["声明", "せいめい", "declaration, statement, proclamation", "B"],
    ["到着", "とうちゃく", "arrival", "A marugoto"],
    ["日記", "にっき", "diary, journal", "A"],
    ["日中", "にっちゅう", "daytime, broad daylight", "A"],
    ["日光", "にっこう", "sunlight", "B"],
    ["日本", "にっぽん", "Japan", "B"],
    ["先日", "せんじつ", "the other day", "marugoto"],
    ["荷物", "にもつ", "luggage; baggage", "A marugoto"],
    ["食物", "しょくもつ", "food, foodstuff", "B"],
    ["書物", "しょもつ", "books", "B"],
    ["作物", "さくもつ", "produce (e.g., agricultural), crops", "B"],
    ["物流", "ぶつりゅう", "logistics", "marugoto"],
    ["営業", "えいぎょう", "business, trade, management", "B marugoto"],
    ["経営", "けいえい", "management, administration", "B"],
    ["営業部", "えいぎょうぶ", "sales department", "marugoto"],
    ["日課", "にっか", "daily work, daily routine", "C"],
    ["課長", "かちょう", "section manager", "B"],
    ["課程", "かてい", "course, curriculum", "B"],
    ["課題", "かだい", "subject, theme, task", "B"],
    ["海外事業課", "かいがいじぎょうか", "overseas business section", "marugoto"],
    ["企画課", "きかくか", "planning section", "marugoto"],
    ["総務課", "そうむか", "general affairs section", "marugoto"],
    ["会議室", "かいぎしつ", "conference room", "B"],
    ["会議", "かいぎ", "business meeting; conference", "B marugoto"],
    ["議員", "ぎいん", "member of the Diet, congress, or parliament", "B"],
    ["議会", "ぎかい", "Diet, congress, parliament", "B"],
    ["議長", "ぎちょう", "chairman", "B"],
    ["不思議", "ふしぎ", "mystery, curiosity", "B marugoto"],
    ["機械", "きかい", "machine, machinery", "A marugoto"],
    ["協議", "きょうぎ", "conference, discussion, negotiation", "C"],
    ["協調", "きょうちょう", "co-operation, conciliation, harmony", "A"],
    ["支給", "しきゅう", "payment, allowance", "A"],
    ["支出", "ししゅつ", "expenditure, expenses", "A"],
    ["支配", "しはい", "rule, control, direction", "A"],
    ["支度", "したくする", "preparation", "B"],
    ["支店", "してん", "branch store (office)", "B"],
    ["支払", "しはらい", "payment", "B"],
    ["支払う", "しはらう", "to pay", "B"],
    ["支社", "ししゃ", "branch office", "marugoto"],
    ["担当", "たんとう", "(in) charge", "B marugoto"],
    ["天気予報", "てんきよほう", "weather forecast", "A"],
    ["予報", "よほう", "forecast, prediction", "A"],
    ["情報", "じょうほう", "information", "marugoto"],
    ["広報", "こうほう", "public relations", "marugoto"],
    ["報告", "ほうこく", "report, information", "C marugoto"],
    ["警告", "けいこく", "warning", "B"],
    ["広告", "こうこく", "advertisement", "B"],
    ["申告", "しんこく", "report, statement", "B"],
    ["募集", "ぼしゅう", "recruitment, taking applications", "picked marugoto"],
    ["輸出", "ゆしゅつする", "export", "A marugoto"],
    ["輸入", "ゆにゅう", "import", "B marugoto"],
    ["連絡", "れんらく", "communication, contact, connection", "B marugoto"],
    ["協力", "きょうりょく", "cooperation, collaboration", "A marugoto"],
    ["強力", "きょうりょく", "powerful, strong", "B"],
    ["最後", "さいご", "last, end", "A"],
    ["最初", "さいしょ", "beginning, first", "A"],
    ["最中", "さいちゅう", "in the middle of", "A"],
    ["最高", "さいこう", "highest, supreme, the most", "B"],
    ["最終", "さいしゅう", "last, closing", "B"],
    ["最低", "さいてい", "least, lowest, worst", "B"],
    ["最近", "さいきん", "recently, nowadays, in recent years", "C"],
    ["近代", "きんだい", "modern times", "A"],
    ["近所", "きんじょ", "neighborhood", "B marugoto"],
    ["近く", "ちかく", "near, nearby", "marugoto"],
]

css = """
.card { font-family: "Hiragino Sans", "Noto Sans JP", "Yu Gothic", sans-serif; text-align: center; font-size: 20px; color: #222; background: #fafafa; }
.kanji { font-size: 96px; line-height: 1.2; margin: 10px 0; }
.word { font-size: 64px; line-height: 1.2; margin: 10px 0; }
.ask { font-size: 16px; letter-spacing: 1px; text-transform: uppercase; padding: 4px 12px; border-radius: 4px; display: inline-block; color: #fff; }
.ask.meaning { background: #555; }
.ask.reading { background: #a0f; }
.ask.vocab { background: #0a6; }
.answer { font-size: 28px; font-weight: bold; margin: 12px 0; }
.label { font-size: 13px; color: #888; text-transform: uppercase; margin-top: 12px; }
.key { color: #a0f; font-weight: bold; }
.rads { margin-top: 14px; padding: 8px; background: #e6f4ff; border-radius: 6px; }
.rads a { color: #0093dd; text-decoration: none; font-weight: bold; }
.parts { margin-top: 14px; padding: 8px; background: #f3e9ff; border-radius: 6px; text-align: left; display: inline-block; }
.part { margin: 4px 0; }
.big { font-size: 26px; margin-right: 8px; }
.used { color: #222; }
.nightMode .card, .card.nightMode { color: #eee; background: #2b2b2b; }
.nightMode .rads { background: #1d3340; }
.nightMode .parts { background: #33264a; }
.nightMode .used { color: #eee; }
"""

radicals_box = '<div class="rads"><div class="label">WaniKani radicals</div>{{Radicals}}</div>'
readings_box = '<div class="label">On\'yomi</div>{{Onyomi}}<div class="label">Kun\'yomi</div>{{Kunyomi}}'
words_box = '<div class="label">Used in</div>{{Words}}'

kanji_model = genanki.Model(
    1735550101,
    "Kanji (Meaning + Key Reading) w/ WaniKani",
    fields=[
        {"name": "Kanji"},
        {"name": "Meaning"},
        {"name": "KeyReadings"},
        {"name": "Onyomi"},
        {"name": "Kunyomi"},
        {"name": "Radicals"},
        {"name": "Words"},
    ],
    templates=[
        {
            "name": "Meaning",
            "qfmt": '<div class="ask meaning">Kanji Meaning</div><div class="kanji">{{Kanji}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer">{{Meaning}}</div>' + readings_box + radicals_box + words_box,
        },
        {
            "name": "Reading",
            "qfmt": '<div class="ask reading">Kanji Reading</div><div class="kanji">{{Kanji}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer key">{{KeyReadings}}</div><div class="label">Meaning</div>{{Meaning}}' + radicals_box + words_box,
        },
    ],
    css=css,
)

word_model = genanki.Model(
    1735550103,
    "Vocab w/ Kanji Breakdown",
    fields=[
        {"name": "Word"},
        {"name": "Reading"},
        {"name": "Meaning"},
        {"name": "Parts"},
    ],
    templates=[
        {
            "name": "Meaning",
            "qfmt": '<div class="ask vocab">Vocab Meaning</div><div class="word">{{Word}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer">{{Meaning}}</div><div class="label">Reading</div>{{Reading}}<br><div class="parts">{{Parts}}</div>',
        },
        {
            "name": "Reading",
            "qfmt": '<div class="ask reading">Vocab Reading</div><div class="word">{{Word}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="answer key">{{Reading}}</div><div class="label">Meaning</div>{{Meaning}}<br><div class="parts">{{Parts}}</div>',
        },
    ],
    css=css,
)

kanji_deck = genanki.Deck(1735550102, "Japanese Class::Kanji")
word_deck = genanki.Deck(1735550104, "Japanese Class::Vocab")


def hiragana(text):
    out = ""
    for ch in text:
        if "ァ" <= ch <= "ヶ":
            out = out + chr(ord(ch) - 96)
        else:
            out = out + ch
    return out


info = {}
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
    all_readings = []

    if onyomi != "-":
        for r in onyomi.split(","):
            r = r.strip()
            if r.endswith("*"):
                on_list.append('<span class="key">' + r[:-1] + "</span>")
                key_list.append(r[:-1])
                all_readings.append(r[:-1])
            else:
                on_list.append(r)
                all_readings.append(r)

    if kunyomi != "-":
        for r in kunyomi.split(","):
            r = r.strip()
            if r.endswith("*"):
                kun_list.append('<span class="key">' + r[:-1] + "</span>")
                key_list.append(r[:-1])
                all_readings.append(r[:-1])
            else:
                kun_list.append(r)
                all_readings.append(r)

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

    info[k] = {
        "meaning": meaning,
        "on": on_text,
        "kun": kun_text,
        "key": key_text,
        "keys": key_list,
        "readings": all_readings,
        "radicals": " + ".join(radical_links),
        "tags": tags.split(),
        "words": [],
    }

for w in words:
    for ch in w[0]:
        if ch in info and w[0] not in info[ch]["words"]:
            info[ch]["words"].append(w[0])


def reading_in_word(k, word_reading):
    for r in info[k]["keys"] + info[k]["readings"]:
        stem = hiragana(r.split("(")[0])
        if stem != "" and stem in word_reading:
            return stem
        if len(stem) > 1 and stem[:-1] + "っ" in word_reading:
            return stem[:-1] + "っ"
    return info[k]["key"]


position = 1
added = []


def add_kanji(k):
    global position
    i = info[k]
    word_list = []
    for w in i["words"]:
        word_list.append(w)
    words_text = "、".join(word_list)
    if words_text == "":
        words_text = "-"
    note = genanki.Note(
        model=kanji_model,
        fields=[k, i["meaning"], i["key"], i["on"], i["kun"], i["radicals"], words_text],
        tags=i["tags"],
        guid=genanki.guid_for(k),
        due=position,
    )
    kanji_deck.add_note(note)
    added.append(k)
    position = position + 1


for w in words:
    word = w[0]
    reading = w[1]
    meaning = w[2]
    tag = w[3]

    parts = []
    for ch in word:
        if ch in info:
            if ch not in added:
                add_kanji(ch)
            used = reading_in_word(ch, reading)
            parts.append(
                '<div class="part"><span class="big">' + ch + "</span>"
                + '<span class="used">' + info[ch]["meaning"] + "</span> · "
                + '<span class="key">' + used + "</span> · "
                + info[ch]["radicals"] + "</div>"
            )

    note = genanki.Note(
        model=word_model,
        fields=[word, reading, meaning, "".join(parts)],
        tags=tag.split(),
        guid=genanki.guid_for("word", word),
        due=position,
    )
    word_deck.add_note(note)
    position = position + 1

for row in kanji:
    if row[0] not in added:
        add_kanji(row[0])

genanki.Package([kanji_deck, word_deck]).write_to_file("Japanese Class.apkg")
print("done:", len(kanji), "kanji,", len(words), "words")
