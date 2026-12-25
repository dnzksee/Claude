"""Samsun'a Çıkış 1919 — Veo prompt listesi (promptlar.md üretir). Gotik dönem sineması.
Gerçek kişilerin adı prompt'a yazılmaz; yalnızca tarif edilir. Paşa her sahnede AYNI tarifle (PASA) yazılır."""
STYLE = ("Style: premium hand-drawn 2D animated feature film, thick clean black outlines, painterly colors with soft cel "
         "shading, expressive but realistic human proportions, richly detailed painted backgrounds. Hollywood historical "
         "epic cinematography with a gothic mood: cold blue-grey fog and gas-lamp light in occupied Istanbul, storm-dark "
         "sea at night, golden dawn light at Samsun, warm golden light at the end; long shadows, volumetric light rays, "
         "deep foreground-midground-background layering, subtle film grain, smooth professional camera movement like a "
         "crane, Steadicam or dolly on a big film set. Everything moves at normal real-time speed, NO slow motion, no "
         "frozen frames; people walk naturally and never glide or slide. Real-world scale: ships, boats, people and "
         "buildings keep realistic proportions and never change size. Recurring characters look exactly the same in "
         "every shot. One continuous shot with no scene cuts, the place never changes, 16:9. Respectful, dignified "
         "historical tone. Family-friendly: no blood, no wounds, no violence shown. No text, no subtitles, no letters on "
         "documents or maps, no dialogue, no speech, no logos, no readable flags.")
MODERN = "2D cartoon animation in the same hand-drawn style, set in the present day: "

PASA = ("the same Ottoman general in every shot: a slim, upright man of 38 of medium height, light ash-blond hair "
        "combed straight back, strikingly pale ice-blue eyes under strong, slightly upward-slanting fair eyebrows, high "
        "prominent cheekbones, a lean angular face with a straight nose and thin firm lips, a neat, thin, well-trimmed light-blond "
        "mustache (no beard), a calm, piercing, determined gaze and a dignified posture; he wears a tall light-grey "
        "astrakhan kalpak (never a fez), a well-tailored khaki-olive 1919 Ottoman Army general's uniform with a high "
        "collar and red collar tabs, a brown leather Sam Browne belt and dark leather riding boots, and outdoors a long "
        "dark grey-green military greatcoat")
KARARGAH = ("his small staff of Ottoman officers of 1919 in khaki uniforms and fur kalpaks, men of different ages, most "
            "with mustaches")
KAPTAN = "the ship's captain, a sturdy middle-aged Turkish seaman with a grey mustache, a dark navy captain's coat and peaked cap"
GEMI = ("the Bandırma: a small, old single-funnel steamship about 47 m long, with a black riveted iron hull streaked with "
        "rust, a white wooden deckhouse, one tall black funnel puffing coal smoke and two thin masts")
FILO = ("Allied warships of 1918: huge dark grey battleships and cruisers with tall smokestacks and big gun turrets "
        "(no readable flags)")
INGILIZ = "British soldiers of 1919 in khaki uniforms with peaked caps and puttees"
HALK = ("Turkish townspeople of 1919: men in fezzes and worn coats, women in headscarves and long dark coats, children "
        "and old men with canes")
ASKER = "tired Ottoman soldiers of 1918 in worn khaki uniforms and cloth helmets (kabalak), some with bandaged arms"

IST = ("Istanbul in 1918-1919: the misty Bosphorus, the long white marble facade of Dolmabahçe Palace on the shore, "
       "great mosques with slender minarets on the hills, wooden Ottoman houses with bay windows, cobbled streets and "
       "gas lamps.")
DENIZ = ("The Black Sea in May 1919: a dark, choppy sea along the Anatolian coast, steep green wooded mountains falling "
         "into the water, tiny fishing villages.")
SAMSUN = ("Samsun in May 1919: a small Ottoman port town on the Black Sea with low stone and wooden houses, a mosque with "
          "a single minaret, a long wooden pier, green hills behind.")
ANADOLU = "Anatolia in 1919: vast steppe plateaus, rocky hills, small towns of mud-brick and stone houses."
B = []


def k(cumle, ozet, p, ses, kamera, yer=IST, modern=False):
    B.append((cumle, ozet, f"{MODERN if modern else ''}{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA 1: gece sisinde İstanbul'dan ayrılan yaşlı gemi, güvertede tek siluet",
  f"Night, thick fog on the Bosphorus: {GEMI} slowly leaves the quay, its lamps glowing; on the deck stands a lone figure in a long greatcoat and a tall kalpak, seen from behind, looking toward the dark sea.",
  "foghorn, lapping water, deep tense strings", "slow low tracking shot along the water toward the ship, rising to the lone figure.")
k(0, "KANCA 2: Paşa'nın gözleri, fener ışığında",
  f"Close-up in lamp light on the ship's deck at night: {PASA}. He slowly lifts his eyes toward the horizon, fog drifting past his face.",
  "wind, heartbeat-like drum", "very slow push-in to his ice-blue eyes.")
# Yenilgi
k(1, "1918: savaşın sonu, siperlerde susan silahlar",
  f"Dusk over a muddy World War I front line: {ASKER} slowly lower their rifles in the trenches as the guns fall silent; smoke drifts over the empty battlefield.",
  "distant last cannon echo, then silence, wind", "slow crane rising from the trench over the battlefield.", yer="A ruined battlefield in 1918.")
k(2, "Yenik ordu, yağmurda eve dönen askerler",
  f"Rain on a muddy country road: a long column of {ASKER} walks home in silence, heads down, past broken carts.",
  "rain, footsteps in mud, sad cello", "slow lateral tracking shot alongside the column.", yer=ANADOLU)
k(4, "Silahlar teslim ediliyor",
  f"A grey military depot yard: {ASKER} stack their rifles into a large pile one by one while their officers watch with sad, proud faces.",
  "metallic clatter of rifles, drizzle", "slow dolly past the officers' faces to the pile of rifles.")
k(5, "Haritaya yayılan gölgeler",
  "Top-down view of an old candle-lit parchment map of Anatolia without any writing: dark shadows shaped like warships slowly spread across the coasts and cities like ink.",
  "ominous low drone, crackling candle", "slow overhead push-in on the map.", yer="A dark study room.")
# İşgal Altında İstanbul
k(6, "13 Kasım 1918: düşman donanması sisli Boğaz'a giriyor",
  f"A foggy grey morning: a long line of {FILO} sails slowly into the Bosphorus, their dark shapes emerging from the fog one after another.",
  "deep ship horns, churning water, ominous brass", "majestic aerial shot from behind the minarets toward the incoming fleet.")
k(7, "Savaş gemileri Dolmabahçe önüne demir atıyor",
  f"Dozens of {FILO} drop anchor in a row in front of the white marble Dolmabahçe Palace; anchor chains rattle into the grey water.",
  "anchor chains rattling, gulls", "slow lateral tracking shot along the warships with the palace behind.")
k(8, "Kıyıda sessizce izleyen halk",
  f"On the shore {HALK} stand in silence watching the warships; an old man slowly lowers his head, a woman holds her child close.",
  "wind, distant ship horn, silence", "slow dolly along the faces in the crowd.")
k(9, "Haydarpaşa'ya gelen tren, cepheden dönen general",
  f"A steam train arrives at the grand stone Haydarpaşa railway station by the sea in the fog; {PASA} steps down from a carriage onto the platform.",
  "train brakes hissing, steam, footsteps", "slow push-in through the steam to him.")
k(10, "Paşa'nın portresi, rüzgârda",
  f"Medium close-up on a quay by the Bosphorus: {PASA}. The wind moves his greatcoat as he turns his head toward the sea.",
  "wind, gulls, solemn strings", "slow half-orbit around him.")
k(11, "Çanakkale'nin komutanı düşman gemilerine bakıyor",
  f"From a window overlooking the Bosphorus, {PASA} looks at the anchored {FILO}; in the glass, the faint reflection of the cliffs and trenches of Gallipoli appears and fades.",
  "distant waves, faint echo of battle, piano", "slow push-in over his shoulder to the warships.")
k(12, "Geldikleri gibi giderler",
  f"{PASA} turns from the window to a fellow officer beside him; he gives a calm, confident small nod while the officer looks at him in surprise.",
  "single piano notes, wind", "slow push-in on his calm face.")
k(13, "Yağmurlu sokakta işgal devriyesi",
  f"Rainy cobbled street at dusk: a patrol of {INGILIZ} marches past shuttered shops while {HALK} step aside into doorways.",
  "rain, marching boots", "low-angle shot from a doorway as the patrol passes.")
# Karanlık Aylar
k(14, "Gece, gaz lambaları altında yabancı askerler",
  f"Night: foreign soldiers of 1919 in various uniforms march under gas lamps through a foggy Istanbul street; a curtain closes in a window above.",
  "boots echoing, distant dog bark", "slow crane down from the window to the street.")
k(15, "Anadolu haritasında yayılan işgal",
  "An old parchment map of Anatolia without any writing on a dark table: small toy soldiers and tiny grey warships are placed by unseen hands along the south, the southeast and the coasts.",
  "clicks of pieces on wood, tense strings", "slow overhead dolly across the map.", yer="A dim candle-lit room.")
k(16, "Yorgun, yoksul halk",
  "A poor Anatolian village at dusk: tired women share a little bread with children by a smoky hearth, an old man stares at an empty field.",
  "wind, crackling fire, sad duduk", "slow dolly from the hearth to the empty field.", yer=ANADOLU)
k(17, "Korku içindeki hükümet",
  "A gloomy Ottoman government council room with heavy curtains: elderly ministers in fezzes and frock coats sit around a long table, whispering nervously and glancing at the window toward the warships.",
  "ticking clock, whispers without words", "slow dolly along the table.")
k(18, "Şişli'deki ev, gece gizli buluşma",
  f"Night inside a modest Istanbul house: by oil-lamp light {PASA} sits with a few trusted officers and friends in fezzes and kalpaks around a table with a map, talking quietly.",
  "low murmurs without words, rain on window, lamp hiss", "slow circling dolly around the table.")
k(19, "Bu millet nasıl kurtulacak? Düşünceli yüzler",
  f"Close-ups in lamp light: the thoughtful faces of {KARARGAH} around the table, then {PASA} in the center, silent and deep in thought.",
  "clock ticking, soft strings", "slow lateral dolly across the faces ending on him.")
k(20, "Pencereden İstanbul çatılarına bakış",
  f"{PASA} stands at a dark window looking over the foggy rooftops and minarets of Istanbul at night, warships' lights on the water.",
  "wind, distant foghorn", "slow pull-back from his face to the window and the city.")
k(21, "Cevap Anadolu'daydı: uçsuz bucaksız bozkır",
  "Dawn breaks over a vast empty Anatolian plateau: golden light spreads across endless hills, wind waves the grass, a lone eagle circles.",
  "wind, rising heroic horns", "majestic aerial crane forward over the steppe.", yer=ANADOLU)
# Görev
k(22, "Beklenmedik bir fırsat: gelen mektup",
  f"In a quiet office, {PASA} reads a sealed letter by the window; he slowly raises his eyes with a faint knowing look.",
  "paper rustle, single harp note", "slow push-in on his face.")
k(23, "Karadeniz köylerinde çeteler",
  "Night in a Black Sea mountain village: a band of armed horsemen with torches rides fast along a muddy path between wooden houses while villagers hide behind shutters.",
  "hooves, dogs barking, wind", "low tracking shot as the riders pass.", yer=DENIZ)
k(24, "İngilizler haritada Karadeniz'i gösteriyor",
  "A British headquarters office of 1919: two British officers in khaki tunics lean over a map of the Black Sea coast without writing and point at the coastline, a cigarette smoking in an ashtray.",
  "murmurs without words, clock", "slow push-in over their shoulders to the map.")
k(25, "Hükümet müfettiş göndermeye karar veriyor",
  "An Ottoman ministry office: an elderly official in a fez presses a heavy seal onto a decree; other officials watch.",
  "stamp thud, clock", "slow push-in to the seal and the document.")
k(27, "Mühürlü belge, imza",
  "Extreme close-up: a hand with a dip pen signs an Ottoman document with no readable writing; red wax drips and a brass seal presses into it.",
  "pen scratching, wax sizzle", "slow macro tracking along the document.")
k(28, "Geniş yetkiler: Doğu Anadolu haritası",
  f"{PASA} stands before a large wall map of eastern Anatolia without writing, lit by a lamp; he traces a long path across it with his finger.",
  "deep strings, lamp hiss", "slow crane from the map to his face.")
k(29, "Tartışılan soru: sarayın loş koridoru",
  "A long dim palace corridor at night with tall candles: a half-open door, two shadowy figures in fezzes whisper and part quickly.",
  "echoing footsteps, whispers without words", "slow Steadicam glide down the corridor toward the door.")
k(30, "Tarihçiler hâlâ tartışıyor",
  "A historian's dark study: piles of old books, yellowed documents and old photographs without faces under a green desk lamp; a magnifying glass rests on a letter.",
  "page turning, clock ticking", "slow overhead dolly across the desk.", yer="An old archive room.")
k(31, "Fırsatı kaçırmayacaktı: kalpağını takıyor",
  f"{PASA} closes a folder firmly, stands up and puts on his tall grey kalpak in front of a window; determination in his eyes.",
  "single drum hit, rising strings", "slow push-in to his face.")
# İzmir'den Gelen Haber
k(33, "15 Mayıs 1919: İzmir'e asker çıkarılıyor",
  "Morning at the harbor of İzmir: troop ships lie at anchor and rows of foreign soldiers in khaki disembark onto the long stone quay lined with elegant buildings and palm trees.",
  "ship horns, marching, murmuring crowd", "slow aerial shot along the quay.", yer="İzmir, May 1919.")
k(34, "Rıhtımda ilk kurşun: gazeteci Hasan Tahsin",
  "On the crowded İzmir quay a brave young Turkish journalist in a dark suit and fez steps forward and raises a revolver to the sky; a puff of smoke, pigeons burst into the air, the crowd turns (no one is hit).",
  "single shot echo, pigeons' wings, crowd gasp", "low-angle shot from behind him, slowly rising.", yer="İzmir, May 1919.")
k(35, "İstanbul'da öfke ve hüzün",
  f"In a rainy Istanbul square {HALK} gather around a man holding a newspaper; faces turn angry and sad, a woman wipes tears.",
  "rain, murmurs without words, sad strings", "slow dolly through the crowd.")
k(36, "Beklemek için zaman kalmadı",
  f"{PASA} stands by a window, his fist tightening; behind him a wall clock's pendulum swings.",
  "loud clock ticking, heartbeat drum", "slow push-in from the clock to his hand and face.")
# Bandırma
k(38, "Rıhtımda bekleyen yaşlı gemi",
  f"Afternoon at the Istanbul quay: {GEMI} waits at the pier, thin smoke rising from its funnel, porters carry crates aboard.",
  "gulls, creaking ropes, harbor bustle", "slow crane descending from the funnel to the gangway.")
k(39, "Paslı gövde, yaşlı gemi",
  f"Close details of {GEMI}: rust-streaked rivets, peeling paint, a faded old lifebuoy, frayed ropes on the deck.",
  "creaking metal, water lapping", "slow macro tracking along the hull.")
k(40, "Yaşlı makineler, kömür kazanları",
  "Inside the old ship's hot engine room: sweating stokers shovel coal into glowing boilers, the old steam engine's pistons pump, steam leaks from pipes.",
  "clanking pistons, hissing steam, roaring fire", "slow Steadicam through the engine room.", yer="Inside an old 1870s steamship.")
k(41, "Paşa ve karargâhı sessizce gemiye biniyor",
  f"{PASA} and {KARARGAH} quietly walk up the gangway of {GEMI} carrying small suitcases, glancing back at the city.",
  "footsteps on wood, gulls, quiet tense music", "slow tracking shot following them up the gangway.")
k(42, "Güvertedeki subaylar",
  f"On the deck, {KARARGAH} stand along the rail looking at Istanbul; the camera passes their serious faces one by one.",
  "wind, ship's bell", "slow lateral dolly along the officers.")
k(43, "Gemi Boğaz'dan Karadeniz'e",
  f"{GEMI} steams up the Bosphorus past waterfront palaces, wooden mansions and minarets, gulls following.",
  "engine thrum, gulls, hopeful strings", "majestic aerial shot following the ship.")
k(44, "Boğaz çıkışında İngiliz kontrolü",
  f"At the northern mouth of the Bosphorus a small British motor launch comes alongside {GEMI}; a British officer climbs aboard and {KAPTAN} hands him the ship's papers.",
  "motor launch engine, waves, tense drums", "slow push-in from the launch to the deck.", yer="The northern Bosphorus near old castle ruins, May 1919.")
k(45, "Herkes nefesini tutmuş",
  f"Tense close-ups on deck: {KARARGAH} watch silently while the British officer slowly reads the papers.",
  "silence, wind, one heartbeat", "slow dolly across the tense faces.", yer="The northern Bosphorus, May 1919.")
k(46, "İzin verildi, Karadeniz'e açılış",
  f"The British launch pulls away; {GEMI} sails out of the Bosphorus into the open Black Sea as sunlight breaks through the clouds.",
  "ship horn, rising heroic music, waves", "majestic aerial pull-back revealing the open sea.", yer=DENIZ)
# Karadeniz'de Üç Gün
k(47, "Zor yolculuk, dalgalı deniz",
  f"{GEMI} rolls heavily through grey choppy waves, spray over the bow.",
  "waves crashing, creaking hull", "aerial tracking shot beside the ship.", yer=DENIZ)
k(48, "Bozuk pusula",
  "Close-up of an old brass ship's compass in its binnacle: the needle wobbles and swings uncertainly as the ship rocks.",
  "creaking, ticking metal", "slow push-in on the needle.", yer="Inside the wheelhouse of an old steamship.")
k(49, "Kaptan gemiyi kıyıya yakın sürüyor",
  f"In the wooden wheelhouse {KAPTAN} grips the big wheel and looks through the window at the nearby coastline of green mountains.",
  "wheel creaking, waves", "slow push-in over his shoulder to the coast.", yer=DENIZ)
k(50, "Batırılma söylentisi: ufukta karanlık gemi",
  "Night at sea: on the dark horizon the silhouette of a large warship appears, its searchlight slowly sweeping over the waves.",
  "deep ominous drone, distant horn", "slow push-in toward the horizon from the old ship's deck.", yer=DENIZ)
k(51, "Gece kıyıya sokulan gemi",
  f"Night: {GEMI} sails with dimmed lamps close beneath steep dark coastal cliffs, moonlight on the water.",
  "waves on rocks, low engine thrum", "high aerial shot looking down along the cliffs.", yer=DENIZ)
k(52, "Fırtına dalgaları",
  f"A storm: big waves hit the bow of {GEMI}, water rushes across the deck, the masts sway.",
  "storm wind, crashing waves, thunder", "low shot at the bow as a wave breaks.", yer=DENIZ)
k(53, "Paşa güvertede ufka bakıyor",
  f"Grey dawn at sea: {PASA} stands alone at the rail of the deck, greatcoat flapping in the wind, looking toward the horizon.",
  "wind, waves, solemn strings", "slow orbit around him from behind to his profile.", yer=DENIZ)
k(54, "Kamarada plan yapan karargâh",
  f"In a small cabin with a swinging oil lamp, {PASA} and {KARARGAH} lean over a map without writing, planning; the lamp sways with the ship.",
  "creaking cabin, lamp chain clinking, waves", "slow circling dolly around the table.", yer="Inside the old steamship, May 1919.")
# Samsun Sabahı
k(56, "Ufukta Samsun kıyıları",
  "Golden dawn: through the morning mist the coastline of Samsun slowly appears, the minaret and low houses catching the first sun.",
  "gulls, calm sea, hopeful strings", "slow push-in from the ship's bow toward the coast.", yer=SAMSUN)
k(57, "Demir atılıyor",
  f"{GEMI} stops off the harbor; its heavy anchor drops and the chain rattles into the calm golden water.",
  "anchor chain rattling, splash", "low shot near the water following the anchor.", yer=SAMSUN)
k(58, "Samsun'daki İngiliz askerleri",
  f"On the Samsun shore, a few {INGILIZ} stand guard near a warehouse, watching the ship offshore with binoculars.",
  "gulls, distant voices without words", "slow lateral tracking shot behind the soldiers.", yer=SAMSUN)
k(59, "Sandalla kıyıya",
  f"A wooden rowing boat carries {PASA} and a few of {KARARGAH} across the calm golden water toward the pier; sailors row steadily.",
  "oars splashing, gulls, rising music", "aerial shot following the boat toward the shore.", yer=SAMSUN)
k(60, "İskelede Anadolu toprağına ilk adım",
  f"{PASA} steps from the rowing boat onto the old wooden pier of Samsun; close on his boot touching the boards, then he straightens and looks toward the hills; a few townspeople watch.",
  "boot on wood, heroic music swell", "low-angle shot from the pier rising to his face.", yer=SAMSUN)
k(61, "Dönüm noktası: iskeleden Anadolu'ya yükselen kamera",
  f"{PASA} walks along the pier toward the town in the golden morning light with his officers behind him.",
  "triumphant orchestral swell, gulls", "majestic crane rising from the pier over the town to the green hills of Anatolia.", yer=SAMSUN)
k(62, "Yıllar sonra Nutuk: masada el yazması",
  "A quiet study at night, years later: an old manuscript with handwriting that cannot be read lies on a desk under a lamp, a fountain pen beside it, a kalpak resting on the chair.",
  "pen scratching, clock, soft piano", "slow push-in to the first page.", yer="Ankara, 1927.")
# İlk Adımlar
k(64, "Mıntıka Palas oteli",
  f"A two-storey stone hotel with tall windows on the Samsun seafront; {PASA} and {KARARGAH} enter through the door.",
  "gulls, footsteps", "slow crane down from the hotel's roof to the entrance.", yer=SAMSUN)
k(65, "Telgraf gece gündüz susmuyor",
  f"Night in a telegraph room: an operator taps a brass Morse key rapidly while {PASA} dictates beside him, papers piling up.",
  "rapid Morse clicks, lamp hiss", "slow push-in on the Morse key then up to him.", yer=SAMSUN)
k(66, "Mesajlar Anadolu'ya yayılıyor",
  "Telegraph poles and wires stretch across mountains and steppe; glowing pulses of light run along the wires to distant towns that light up one by one.",
  "electric hum, Morse rhythm, rising music", "majestic aerial shot following the wires.", yer=ANADOLU)
k(67, "İngilizler onu izliyor",
  "From a dark window across the street a British officer in khaki watches the hotel through binoculars and writes in a notebook.",
  "clock, pencil scratching", "slow push-in over his shoulder to the hotel.", yer=SAMSUN)
k(68, "Havza'ya yolculuk",
  f"An open 1910s automobile drives along a dusty mountain road through green hills; {PASA} sits in the back looking at the landscape.",
  "old engine rumble, birds", "aerial tracking shot following the car.", yer="The road from Samsun to Havza, May 1919.")
k(69, "Havza'dan miting çağrısı",
  f"In the small town square of Havza, {PASA} stands on the steps of a stone building and addresses a gathering crowd of {HALK}.",
  "crowd murmur, wind", "slow crane over the crowd toward him.", yer="Havza, a small Anatolian town with a hot spring bathhouse, May 1919.")
k(70, "Meydanlar doluyor",
  f"A huge crowd of {HALK} fills a town square in front of a mosque; people raise their hands and caps (no banners with writing).",
  "large crowd roar without words, drums", "majestic high crane over the square.", yer=ANADOLU)
k(71, "Amasya, gece, genelge yazılıyor",
  f"Night in Amasya: old Ottoman houses along the river under cliffs with ancient rock tombs; inside a lit room {PASA} and {KARARGAH} write at a table.",
  "river flowing, pen scratching", "slow push-in from the river to the lit window.", yer="Amasya, June 1919.")
k(73, "Yeni dönemin habercisi: Amasya'da şafak",
  "Dawn rises over Amasya, golden light touching the cliffs, the river and the rooftops; birds fly up.",
  "birds, rising hopeful music", "majestic aerial pull-back over the town.", yer="Amasya, June 1919.")
# Bir Milletin Uyanışı
k(74, "Erzurum ve Sivas kongreleri",
  "Delegates in fezzes, kalpaks and coats walk through snow toward a stone school building in a mountain town for a congress.",
  "wind, footsteps in snow, hopeful strings", "slow crane down to the delegates.", yer="Erzurum, summer 1919, snow-capped mountains behind.")
k(75, "Direniş grupları tek çatı altında",
  f"Inside a hall, delegates from different regions shake hands and sit together around a long table; {PASA} at the head of the table.",
  "murmurs without words, applause", "slow dolly along the table to him.", yer="Sivas, September 1919.")
k(76, "1920 Ankara, Meclis açılıyor",
  "A modest two-storey stone building in Ankara on a spring day; deputies in fezzes, kalpaks and coats walk up its steps.",
  "crowd murmurs, solemn music", "slow crane down to the entrance.", yer="Ankara, April 1920: a small Anatolian town with a castle on the hill.")
k(77, "Sakarya ve Dumlupınar zaferleri",
  "Dawn on the Anatolian steppe: Turkish cavalry in kalpaks charges across the plain with dust rising behind them (no fighting or wounds shown).",
  "thundering hooves, heroic orchestra", "aerial tracking shot beside the charging cavalry.", yer=ANADOLU)
k(78, "Ekim 1923: son işgal askerleri İstanbul'dan ayrılıyor",
  f"October 1923, a sunny day: columns of {INGILIZ} march along the Istanbul quay and board their ships while {HALK} watch.",
  "marching boots, crowd murmur", "slow lateral tracking shot along the quay.")
k(79, "Geldikleri gibi gittiler: gemiler Boğaz'dan çıkıyor",
  f"{FILO} sail away out of the Bosphorus into the distance; the fog lifts and bright sunlight floods over the city and the minarets.",
  "ship horns fading, swelling triumphant music", "majestic aerial shot from the minarets watching the ships leave.")
k(81, "Dört yıl: hatıradaki yaşlı gemi",
  f"Golden sunset: {GEMI} sails on a calm sea, glowing softly like a memory, gulls around it.",
  "gentle waves, emotional strings", "slow aerial orbit around the ship.", yer=DENIZ)
# Bugün
k(82, "19 Mayıs gençliğe armağan",
  "young people in white sports clothes run joyfully into a sunny stadium and perform a gymnastic show together while families cheer (no readable flags or text).",
  "cheering, upbeat festive music", "majestic crane over the stadium.", yer="A stadium in Turkey on a sunny May day.", modern=True)
k(83, "Gençlik ve Spor Bayramı kutlaması",
  "children and teenagers in white clothes march happily through a city square decorated with red ribbons, waving to families.",
  "festive drums, children's laughter", "slow lateral tracking shot along the parade.", yer="A Turkish city square on 19 May.", modern=True)
k(84, "Samsun'da müze gemi",
  f"an exact replica of {GEMI} rests as a museum ship on the Samsun seafront; families with children walk on its deck and take photos.",
  "gulls, families chatting without words", "slow crane rising from the visitors to the funnel.", yer="Samsun today, a modern seafront park.", modern=True)
k(85, "Yaşlı gemi, yorgun millet, kararlı insanlar",
  f"Dawn at sea: {GEMI} sails toward the rising sun with {PASA} and {KARARGAH} standing on the deck.",
  "emotional orchestral build, waves", "slow aerial pull-back revealing the vast sea and sunrise.", yer=DENIZ)
k(86, "Final: Samsun iskelesinde güneşe bakan Paşa",
  f"Golden sunrise on the Samsun pier: {PASA} stands looking toward the hills of Anatolia, his greatcoat moving in the wind.",
  "orchestral finale, gulls", "majestic crane rising from behind him over the town to the sun.", yer=SAMSUN)
k(87, "Kapanış kartı arkası: sisli denizde gemi",
  f"Dusk, mist on the sea: {GEMI} sails slowly into the fog, its lamps glowing.",
  "foghorn, soft waves, quiet music", "static wide shot with very slow push-in.", yer=DENIZ)

CIZIM = {3: "kart: MONDROS · 30 Ekim 1918", 26: "kart: 30 Nisan 1919 · 9. Ordu Müfettişi",
         32: "kart: 15 Mayıs 1919 · İZMİR", 37: "kart: 16 Mayıs 1919", 55: "kart: 19 MAYIS 1919",
         63: "kart: Nutuk'un ilk cümlesi", 72: "kart: Amasya Genelgesi sözü", 80: "kart: 29 Ekim 1923"}

REFERANS = (f"Character reference sheet, 2D hand-drawn animated feature film style, thick clean black outlines, soft cel "
            f"shading, neutral light background: {PASA}. Show him front view, three-quarter view and profile, full body "
            f"and a head close-up, consistent design. No text, no labels.")

if __name__ == "__main__":
    LISTE = ", ".join(f"**SM{n:02d}**" for n, (_, _, p) in enumerate(B, 1) if PASA in p) + "  _(SM01: arkadan siluet, isteğe bağlı)_"
    out = ["# Samsun'a Çıkış 1919 — Veo prompt'ları (gotik dönem sineması)\n",
           "## ⭐ ÖNCE: Paşa'nın karakter referansı (tutarlılık için en önemli adım)",
           "1. Gemini'de **resim** olarak aşağıdaki prompt'u üret. Yüz, kalpak, üniforma tam istediğimiz gibi olana kadar yeniden üret.",
           "2. Beğendiğin referans resmini sakla. **Paşa'nın geçtiği her klipte** (aşağıda 👤 işaretli) Veo'ya bu resmi **referans görsel olarak ekle**, sonra prompt'u yapıştır.",
           "3. Referans olmadan da prompt'larda aynı tarif kelimesi kelimesine var, ama resimle çok daha tutarlı olur.\n",
           f"```\n{REFERANS}\n```\n",
           "## 👤 Paşa'nın olduğu klipler (referans görseli eklenecek)\n" + LISTE + "\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla kaydet (`SM01.mp4`, `SM02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. "
           "3 parti: **1. parti SM01–SM27**, **2. parti SM28–SM54**, **3. parti SM55–son**.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        if n in (1, 28, 55):
            out.append(f"\n# ===== {(n - 1) // 27 + 1}. PARTİ =====\n")
        if PASA in p:
            bas = f"## 👤 SM{n:02d} · PAŞA VAR → REFERANS GÖRSELİ EKLE"
        elif n == 1:
            bas = f"## 👤? SM{n:02d} · Paşa arkadan siluet → referans görseli isteğe bağlı"
        else:
            bas = f"## SM{n:02d} · Paşa yok → görselsiz üret"
        out.append(f"{bas}\n_{'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}_\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 88) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip,", sum(PASA in p for _, _, p in B), "Paşa'lı, eksik:", eksik)
