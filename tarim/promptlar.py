"""Tarım Mumyaları — Veo prompt listesi (promptlar.md üretir). Epik çöl sineması, saygılı ve korkutmayan mumyalar."""
STYLE = ("Style: premium hand-drawn 2D animated feature film, thick clean black outlines, rich painterly colors with "
         "soft cel shading, expressive faces, richly detailed painted backgrounds. Epic desert cinematography: "
         "anamorphic widescreen look, subtle film grain, golden-hour and blue-hour light, heat shimmer, blowing sand "
         "and dust in volumetric light rays, huge sense of scale, deep foreground-midground-background layering, smooth "
         "professional camera movement like a crane, Steadicam or dolly on a big film set. Real-world scale. Smooth "
         "natural character animation, people never glide or slide, one continuous shot with no scene cuts, the place "
         "never changes, 16:9. Respectful and family-friendly: preserved ancient people look peaceful, like they are "
         "sleeping, never scary, no decay, no skulls, no blood. No text, no subtitles, no dialogue, no speech, no "
         "logos, no flags.")
CAG = ("The Tarim Basin in the Bronze Age, about 2000 BC: a river oasis with poplar and tamarisk trees at the edge of "
       "huge sand dunes; people with light-brown and reddish-brown hair and light skin wear felt hats with feathers, "
       "wool capes, plaid/tartan-like woven wool clothing and leather boots; they herd cattle, sheep and goats and "
       "grow wheat and millet; no metal armor, no buildings of stone.")
COL = "The Taklamakan Desert in northwest China: endless golden sand dunes."
MODERN = {11, 12, 24, 25, 37, 38, 44}
B = []


def k(cumle, ozet, p, ses, kamera, yer=CAG):
    if cumle in MODERN:
        B.append((cumle, ozet, "IMPORTANT: hand-drawn 2D cartoon animation, NOT photorealistic, NOT live action, all "
                               f"people are cartoon characters. {p} Camera: {kamera} Sound: {ses}. {STYLE}"))
    else:
        B.append((cumle, ozet, f"{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA: kumdan çıkan kızıl saçlı, ekoseli giysili uyuyan yüz",
  "Wind slowly blows sand away in a desert, revealing the peaceful face of an ancient man with reddish-brown hair and a calm sleeping expression, a colorful plaid wool cloth at his shoulder; golden sunset light.",
  "wind, sand hiss, mysterious music", "very slow macro push-in as the sand uncovers the face, shallow depth of field.", yer=COL)
k(0, "KANCA 2: yaşayan halk — kızıl saçlı aile çölün kenarında",
  "Golden hour: a Bronze Age family with reddish and light-brown hair, felt hats with feathers and plaid wool clothes walks with their cattle along a river oasis at the edge of giant sand dunes.",
  "wind, cattle bells, epic music", "slow crane rising from the family to reveal the vast desert.")
# Çöl
k(1, "Taklamakan: sonsuz kum tepeleri (havadan)",
  "Endless golden sand dunes stretching to the horizon under a hard blue sky, a lone camel caravan as tiny dots on a ridge.",
  "wind, deep drone", "majestic IMAX-style aerial drone flight over the dune crests.", yer=COL)
k(2, "Kavurucu sıcak, dondurucu gece",
  "Time-lapse over a single giant dune: blazing sun with heat shimmer turns into a freezing starry night with frost forming on the sand.",
  "wind, time whoosh", "locked-off wide time-lapse.", yer=COL)
k(3, "Giren bir daha çıkamaz: kum fırtınasında kervan",
  "A small medieval camel caravan struggles through a huge rising sandstorm, travelers covering their faces with scarves.",
  "howling wind, camel grunts", "low tracking shot alongside the caravan as the sand wall approaches.", yer="The Taklamakan Desert, centuries ago.")
k(5, "Kumların altındaki sır",
  "Cross-section view: the camera sinks from the surface of a dune down through layers of sand to reveal, deep below, a row of old wooden boat-shaped coffins resting in the dark.",
  "deep rumble, mysterious choir", "vertical crane-down through the sand in one continuous move.", yer=COL)
# İlk İzler
k(6, "1900'ler: Avrupalı kâşifler çölde",
  "Early 1900s: European explorers in pith helmets and khaki with a local guide and camels walk across the dunes toward ruins half-buried in sand.",
  "wind, camel bells", "slow tracking shot from behind the expedition, sun flare.", yer="The Taklamakan Desert in the early 1900s.")
k(7, "Kum altındaki terk edilmiş şehir ve eski yazılar",
  "Explorers brush sand from wooden tablets and pottery in the ruins of an abandoned ancient city of mud-brick walls and wooden posts sticking out of the dunes.",
  "brushes, wind", "slow lateral dolly through the ruins, rack focus to a tablet.", yer="The Taklamakan Desert in the early 1900s.")
k(8, "1934: arkeolog ve rehber direkli tepeye ulaşıyor",
  "1934: a Swedish archaeologist in a hat and round glasses with a local Uyghur guide climb a sand hill and stop in awe before a forest of tall weathered wooden poles sticking out of the hilltop.",
  "wind, rising music", "low-angle hero shot from behind the poles, slow crane up.", yer="The Taklamakan Desert in 1934.")
k(9, "Küçük Nehir Mezarlığı: direk ormanı",
  "Dusk: a lonely sand hill covered with hundreds of tall dark wooden poles, oar-shaped and post-shaped, standing like a strange forest against a purple sky.",
  "wind whistling through poles", "slow 360-degree aerial orbit around the hill.", yer=COL)
k(10, "70 yıl bekleyiş: kum tepeyi örtüyor",
  "Time-lapse over decades: sand dunes slowly move and bury the pole-covered hill until only the tips of the poles show, seasons and storms passing.",
  "time whoosh, wind", "locked-off wide time-lapse.", yer=COL)
# Uyuyan Yüzler
k(11, "1970-80'ler: Çinli arkeologlar kazıda",
  "1980s: Chinese archaeologists in work clothes and sun hats dig carefully in the desert with trowels and brushes under a large shade canopy.",
  "trowels scraping, wind", "slow crane down into the excavation.")
k(12, "Kumdan çıkan iyi korunmuş beden (huzurlu)",
  "An archaeologist gently brushes sand away revealing a peacefully preserved ancient woman wrapped in a wool blanket, her face calm like she is asleep; the team gathers around amazed.",
  "soft brushes, gentle music", "slow top-down crane rotating down to the faces of the amazed team.")
k(13, "Mısır mumyası değil: sargısız, doğal",
  "A split-feeling single shot in a museum hall: on one side an Egyptian mummy wrapped in linen bandages in a glass case, and the camera slides to a naturally preserved Tarim woman in a wool cloak in another glass case, peaceful and unwrapped.",
  "museum hush", "slow lateral dolly from one glass case to the other.", yer="A modern museum hall.")
k(14, "Kuru ve tuzlu toprak koruyor",
  "Close-up: dry salty desert ground with white salt crystals sparkling in the sun, a gentle wind moving fine dry sand grains.",
  "wind, soft crackle", "macro slow push-in, shallow depth of field.", yer=COL)
k(15, "Saçlar, kirpikler, kıyafetler ilk günkü gibi",
  "Extreme close-up, respectful and gentle: the preserved woven wool fabric with fine colorful threads, a braid of light-brown hair and a delicate felt hat with feathers lying on sand.",
  "soft wind, gentle music", "slow macro tracking shot along the textures, rack focus.", yer=COL)
k(16, "Loulan Güzeli: 3800 yıl önce yaşayan kadın",
  "Reconstruction: a beautiful young woman with long light-brown hair under a felt hood decorated with a goose feather stands by a river oasis in the evening, smiling softly, holding a woven basket.",
  "river, birds, warm music", "slow push-in on her face, golden backlight.")
k(17, "Huzurlu yüz, omuzlara dökülen saçlar",
  "The same woman lies peacefully on a wool blanket under the stars as if asleep, her long hair spread over her shoulders, wrapped in her cloak; the scene feels calm and respectful.",
  "night wind, soft choir", "slow crane rising from her calm face to the starry sky.")
# Kızıl Saçlı Adam
k(18, "Çerçen Adamı: uzun boylu, kızıl saçlı",
  "Reconstruction: a very tall man with reddish-brown hair stands proudly at the edge of the dunes at sunset, wearing a red wool tunic, his face painted with yellow and red spiral designs.",
  "wind, epic drums", "extreme low-angle hero shot, slow dolly-in.")
k(20, "Yüzündeki sarı-kırmızı desenler",
  "Close-up: an elder carefully paints yellow and red spiral and sun designs on the tall man's temples with a small brush and ochre paste by firelight.",
  "fire crackle, soft chanting hum", "macro close-up, rack focus from the brush to his eyes.")
k(21, "Kırmızı tunik ve ekoseli çoraplar",
  "The tall man pulls on brightly colored plaid woolen leggings and ties his red wool tunic; colorful wool garments hang drying nearby.",
  "fabric rustle", "slow vertical tilt from his boots and leggings up to his tunic.")
k(22, "Ekose kumaş dokuyan kadınlar",
  "Women weave plaid-patterned wool cloth on simple wooden looms in the shade of poplar trees, colorful yarn baskets around them.",
  "loom clicks, birds", "slow lateral dolly along the looms, close-up of the plaid pattern forming.")
k(23, "Bilim dünyası şaşkın",
  "A 1980s conference room: scholars in suits stare in surprise at a projected picture of the plaid fabric and a map of Asia (no readable text), murmuring.",
  "projector hum, murmurs", "slow dolly along the surprised faces.", yer="A university lecture room in the late 1980s.")
# Kayıklardaki Mezarlar
k(24, "2000'ler: arkeologlar direkli tepeye dönüyor",
  "2000s: a convoy of off-road vehicles crosses the dunes and a team of Chinese archaeologists climbs toward the hill covered with wooden poles.",
  "engines, wind", "aerial tracking shot following the convoy.")
k(25, "Direk ormanı: yüzlerce tahta direk",
  "Archaeologists walk among hundreds of tall weathered wooden poles on the hilltop, looking up at them in wonder.",
  "wind whistling", "slow Steadicam glide between the poles, looking up.")
k(26, "Kayık şeklinde tabutlar, inek derileri",
  "Bronze Age funeral at dusk: people place a wooden boat-shaped coffin into the sand under a tall pole and gently cover it with a cattle hide, torches burning.",
  "soft mourning song, wind", "slow crane up from the coffin to the poles and the sky.")
k(27, "4000 yıl önce gömülenler",
  "Inside the boat-shaped wooden coffin (respectful view): a peacefully resting person wrapped in a wool cape with a felt hat, small baskets beside them, warm torchlight.",
  "silence, soft hum", "slow top-down push-in.")
k(28, "Keçe şapkalar, yün pelerinler, deri çizmeler",
  "A Bronze Age craftsman finishes a pointed felt hat with feathers while another sews leather boots outside a reed hut by the river.",
  "sewing, river", "slow orbit around the craftsmen.")
k(29, "Buğday, darı ve küçük sepetler",
  "Hands place small woven grass baskets filled with wheat grains and millet beside a resting person in a boat coffin, torchlight glowing.",
  "soft rustle", "macro close-up of the grains, shallow depth of field.")
k(30, "Boynunda peynir!",
  "A woman makes cheese: she stirs milk in a leather bag, then shapes small lumps of cheese and ties a little pouch of cheese on a string; children watch curiously.",
  "milk splashing, laughter", "slow push-in from the milk to the cheese pouch.")
k(31, "Dünyanın en eski peynirlerinden biri",
  "Modern lab: a scientist in a white coat looks through a microscope at tiny yellow crumbs in a petri dish and smiles in amazement.",
  "lab hum, soft music", "slow push-in from the petri dish to her face.", yer="A modern laboratory.")
# Kimdi Bu İnsanlar?
k(32, "Nereden gelmişlerdi? Çöl ufkuna bakan halk",
  "Silhouettes of Bronze Age people standing on a dune ridge at sunrise, looking toward the far horizon, wind blowing their capes and hair.",
  "wind, haunting flute", "wide silhouette shot, slow lateral dolly.")
k(33, "Batı bozkırlarından göç teorisi",
  "A long caravan of people with ox-drawn carts and herds crossing wide green steppe grasslands toward distant mountains under a big sky.",
  "wind, hooves, epic music", "epic high aerial tracking shot.", yer="The Central Asian steppe in the Bronze Age.")
k(34, "Doğu ile batı arasında gizli bağlantı",
  "A golden thread of light travels across an animated painted map-like landscape from western steppes over mountains to the desert oasis (no text).",
  "shimmering whoosh", "slow aerial pan following the golden line.", yer="A stylized painted landscape of Central Asia.")
k(35, "Çok sonra konuşulan Avrupa dilleriyle akraba dil",
  "Centuries later in an oasis city: a scribe writes on a wooden tablet in an old script (unreadable) while monks and merchants talk around him.",
  "quill, murmurs", "slow push-in to the tablet.", yer="A Silk Road oasis city about 1,500 years ago.")
k(36, "Cevap DNA'larında saklı",
  "A glowing double helix of DNA slowly rises out of desert sand and turns in the golden sunset light.",
  "shimmering music", "slow orbit around the glowing helix.", yer=COL)
# DNA'nın Söyledikleri
k(38, "Sonuç herkesi şaşırttı: laboratuvar",
  "Present day: geneticists in a lab gather around a computer screen showing colorful DNA charts (no readable text), gasping and smiling in surprise.",
  "lab hum, gasp", "slow dolly-in over their shoulders to their surprised faces.")
k(39, "Uzaktan gelen göçmenler değildi",
  "The long migrating caravan on the steppe slowly fades away like a mirage in the heat shimmer, leaving the desert oasis and its people standing in place.",
  "wind, soft whoosh", "locked-off wide shot, gentle push-in.")
k(40, "Buz Çağı'ndan gelen çok eski bir halk",
  "Ice Age Asia: hunters in fur clothing walk across a snowy steppe with mammoths in the distance; the shot is lit with cold blue light.",
  "wind, distant mammoth call", "slow tracking shot alongside the hunters.", yer="Northern Asia during the Ice Age, about 20,000 years ago.")
k(41, "Kapılarını dünyaya kapatmadılar: komşularla buluşma",
  "At the oasis, the red-haired Tarim people welcome traders from the east and west, exchanging baskets of grain, sheep and pottery with smiles.",
  "friendly chatter, music", "slow 360-degree orbit around the meeting.")
k(42, "Buğday, darı, inek ve peynir",
  "A busy oasis village scene: people harvest wheat, children herd cows, women make cheese, all at golden hour.",
  "village sounds, warm music", "slow crane over the lively village.")
k(43, "Genleri yerli, kültürü dünyaya açık",
  "A family of the Tarim people stands together at sunset in front of their oasis, the giant dunes behind them, smiling proudly.",
  "warm music, wind", "slow pull-back to a wide shot.")
# Bugün
k(44, "Bugün müzede",
  "Present day: visitors in a modern museum quietly look at a peaceful ancient woman in a wool cloak resting in a glass case under soft lighting.",
  "museum hush", "slow lateral dolly past the visitors toward the case.")
k(45, "Kumların altında bekleyen mezarlar",
  "Sunset over the dunes: the wind uncovers the tip of an old wooden pole sticking out of the sand, a lizard runs past.",
  "wind, mysterious music", "slow macro push-in to the pole tip, then rack focus to the endless dunes.", yer=COL)
k(46, "Final: yıldızlar altında direk ormanı",
  "Night: the hill with hundreds of wooden poles stands under the Milky Way, and for a moment glowing silhouettes of the ancient people appear among the poles and fade away.",
  "epic final choir, wind", "slow majestic crane rising from the poles into the stars.", yer=COL)

CIZIM = {4: "kart: harita (Tarım Havzası, Taklamakan)", 19: "kart: ~3000 yıl / ~2 metre", 37: "kart: 2021 DNA"}

if __name__ == "__main__":
    out = ["# Tarım Mumyaları — Veo prompt'ları (epik çöl sineması)\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla yükle (`T01.mp4`, `T02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. Fotoğraf değil, hepsi video olsun. "
           "Mumyalar her zaman huzurlu, uyuyor gibi; korkutucu değil.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        out.append(f"## T{n:02d} · {'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 47) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip, eksik:", eksik)
