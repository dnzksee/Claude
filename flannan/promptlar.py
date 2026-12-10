"""Flannan Adaları Deniz Feneri (1900) — Veo prompt listesi (promptlar.md üretir). Fırtınalı gotik sinema dili."""
STYLE = ("Style: premium hand-drawn 2D animated feature film with a dark stormy gothic mood, thick clean black outlines, "
         "painterly colors with soft cel shading, expressive faces, richly detailed painted backgrounds. Cinematography: "
         "slate-grey skies, towering Atlantic waves, white spray on black cliffs, sweeping lighthouse beams through mist "
         "and rain, warm oil-lamp light in empty rooms against cold blue darkness, deep foreground-midground-background "
         "layering, subtle film grain, smooth professional camera movement like a crane, Steadicam, helicopter or dolly "
         "on a big film set. Real-world scale. Respectful and mysterious, not a horror film: no bodies, no blood, the "
         "moment the keepers disappear is never shown. Smooth natural character animation, people never glide or slide, "
         "one continuous shot with no scene cuts, the place never changes, 16:9. No text, no subtitles, no dialogue, no "
         "speech, no logos, no flags.")
ADA = ("Eilean Mòr in the Flannan Isles, Outer Hebrides, Scotland, in December 1900: a small steep grassy island with "
       "sheer black cliffs, a white stone lighthouse tower with a single-storey keepers' building on the summit, a stone "
       "path and steps down to concrete landings with iron railings and a crane, a tiny ruined stone chapel, seabirds.")
BEKCILER = ("three Scottish lighthouse keepers of 1900 in dark navy uniforms and peaked caps: an older bearded principal "
            "keeper, a younger clean-shaven keeper and a sturdy keeper with a thick mustache")
MODERN = {44}
B = []


def k(cumle, ozet, p, ses, kamera, yer=ADA):
    if cumle in MODERN:
        B.append((cumle, ozet, "IMPORTANT: hand-drawn 2D cartoon animation, NOT photorealistic, NOT live action. "
                               f"{p} Camera: {kamera} Sound: {ses}. {STYLE}"))
    else:
        B.append((cumle, ozet, f"{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA: fırtınada sönük fener, dev dalgalar",
  "Night storm: huge waves explode against the black cliffs below the lighthouse, but the lighthouse lantern at the top is completely dark; lightning flashes.",
  "thunder, crashing waves, howling wind, ominous strings", "helicopter-style aerial shot circling the dark lighthouse through rain.")
k(0, "KANCA 2: boş mutfak, durmuş saat",
  "Inside an empty 1900 lighthouse kitchen lit by grey daylight: a wall clock with its pendulum completely still, a cold black iron stove, three chairs pushed in neatly at a bare table.",
  "silence, wind outside, a single creak", "very slow push-in toward the stopped clock.")
# Yedi Avcı
k(1, "Atlas Okyanusu'nda küçük adalar (havadan)",
  "A cluster of small rocky islands in a vast grey Atlantic Ocean under heavy clouds, far from the coast of Scotland.",
  "wind, distant gulls", "majestic high aerial flight low over the waves toward the islands.", yer="The Flannan Isles in 1900.")
k(2, "Yedi Avcı: denizcilerin gözünden",
  "Old fishermen in a wooden sailing boat in rough sea look toward seven dark rocky islands on the horizon and shake their heads, one making a protective sign.",
  "waves, creaking wood", "over-the-shoulder shot from the boat toward the islands.", yer="The sea near the Flannan Isles in the 1890s.")
k(3, "Sarp kayalıklar, dev dalgalar",
  "Giant waves crash into towering black sea cliffs, sending white spray high into the air; seabirds wheel in the wind.",
  "roaring waves, wind", "low-angle slow-motion shot of a wave hitting the cliff, crane up through the spray.", yer="The cliffs of the Flannan Isles.")
k(4, "Eski şapel kalıntıları ve deniz kuşları",
  "A tiny roofless ancient stone chapel on a grassy island slope, thousands of puffins and gulls around it, wind flattening the grass.",
  "seabird calls, wind", "slow Steadicam approach to the chapel doorway.", yer="Eilean Mòr before the lighthouse, 1890s.")
k(5, "Geceleri orada kalmaktan çekinen yöre halkı",
  "Dusk: shepherds hurriedly load sheep into a small boat to leave the island before dark, looking nervously back at the darkening island.",
  "sheep bleating, waves, uneasy music", "slow push-in on the shepherds' worried faces.", yer="Eilean Mòr, 1890s.")
# Fener
k(6, "Tehlikeli kayalıklar ve gemiler",
  "Night: a steamship sails dangerously close to hidden rocks in a storm, its crew shouting and pointing as waves break over the reef.",
  "storm, ship horn, waves", "wide shot from the rocks toward the ship.", yer="The sea near the Flannan Isles, 1890s.")
k(7, "Adanın tepesine fener inşa ediliyor",
  "Workers in 1890s clothes haul stone blocks with ropes and pulleys up the island slope and build a white lighthouse tower on the summit.",
  "hammering, ropes, wind", "slow crane rising from the workers to the top of the tower.", yer="Eilean Mòr, 1896-1899.")
k(9, "Üç bekçi feneri karşılıyor",
  f"{BEKCILER} stand proudly in front of the white lighthouse on a sunny windy day, then turn and walk inside.",
  "wind, gulls, warm music", "slow dolly-in toward the three men, sun flare from behind the tower.")
k(10, "Her gece feneri yakmak",
  f"Evening: the bearded keeper lights the big oil lamp inside the lantern room at the top of the tower; the huge lens begins to rotate and a beam sweeps out over the dark sea.",
  "flame whoosh, clockwork ticking", "slow orbit around the keeper and the glowing lens, then follow the beam out to sea.")
k(11, "Her iki haftada bir erzak gemisi",
  "A small steam relief ship arrives at the island landing in calm weather; keepers carry wooden supply boxes up the stone steps and wave.",
  "steam engine, gulls, cheerful music", "aerial crane from the ship up the steps to the lighthouse.")
# Sönen Işık
k(12, "15 Aralık 1900: geçen gemi",
  "Night, rough sea: a steamship passes in the distance; an officer on the bridge raises a brass telescope toward the islands.",
  "wind, waves, ship engine", "over-the-shoulder shot from the bridge.", yer="The Atlantic near the Flannan Isles, 15 December 1900.")
k(13, "Fener yanmıyor",
  "Through the telescope view: the lighthouse tower on the island stands completely dark against the stormy night sky, no beam at all.",
  "eerie silence, wind", "slow push-in on the dark tower, lightning flash.")
k(14, "Kaptan limana bildiriyor, günler geçiyor",
  "A ship captain writes a report at a harbour office desk by lamplight while a calendar on the wall flips through pages (no readable text) and rain lashes the window.",
  "rain, pages flipping", "slow push-in to the desk, the calendar in the background.", yer="A Scottish harbour office, December 1900.")
k(15, "Okyanusta büyük fırtınalar",
  "Massive storm waves roll across the open Atlantic under black clouds; a lone seabird struggles against the wind.",
  "roaring storm", "low tracking shot skimming over the giant waves.", yer="The North Atlantic, December 1900.")
k(16, "Hesperus 26 Aralık'ta adaya varıyor",
  "Grey morning, heavy swell: a small steam relief ship fights through the waves toward the island, smoke trailing from its funnel.",
  "engine, waves, tense music", "aerial tracking shot alongside the ship.", yer="The sea at the Flannan Isles, 26 December 1900.")
# Boş Ada
k(17, "İskelede kimse yok",
  "The concrete landing at the foot of the island is empty; waves wash over the lowest steps, no one is waiting.",
  "waves, wind, silence", "slow push-in from the sea toward the empty landing.")
k(18, "Bayrak yok, karşılayan yok",
  "The empty flagpole on the island summit next to the lighthouse, its rope flapping loosely in the wind, no flag.",
  "rope clinking, wind", "low-angle slow tilt up the empty flagpole.")
k(19, "Düdük ve işaret fişeği, cevap yok",
  "The relief ship blows its steam whistle and a crewman fires a bright signal rocket into the grey sky; everyone watches the silent island.",
  "steam whistle, rocket whoosh, silence after", "wide shot from the ship's deck toward the island.")
k(20, "Yeni bekçi kayalıklara tırmanıyor",
  "A young relief keeper in an oilskin coat and cap climbs the steep stone steps up the cliff toward the lighthouse, wind pushing against him.",
  "wind, footsteps on stone, heartbeat drum", "tracking shot from behind him up the steps.")
k(21, "Kapı kapalı, içeri giriyor",
  "The relief keeper pushes open the heavy wooden door of the keepers' building; it creaks open into a dim corridor.",
  "door creak, silence", "slow push-in over his shoulder into the dark corridor.")
k(22, "Durmuş saat, soğuk ocak",
  "The relief keeper stands in the empty kitchen, staring at the stopped wall clock and the cold iron stove with old ashes.",
  "silence, wind outside", "slow orbit around him in the cold kitchen.")
k(23, "Boş yataklar",
  "A small bedroom with three neatly made empty iron beds lit by grey window light, a coat hook on the wall.",
  "silence, distant waves", "slow lateral dolly along the empty beds.")
k(24, "İçini garip bir his kaplıyor",
  "The relief keeper steps back outside and looks around the windswept island, shivering, a strange uneasy feeling on his face as seabirds circle above.",
  "wind, eerie choir", "slow 360-degree orbit around him.")
# İpuçları
k(25, "Adayı karış karış arıyorlar",
  "Men from the relief ship search the island in the rain, calling with cupped hands, checking cliffs, the chapel ruins and the landings.",
  "wind, distant calls without words", "high crane shot over the searching men.")
k(27, "Üç yağmurluktan ikisi yok",
  "A row of three iron coat hooks in the lighthouse hallway: two hooks are empty, one still holds a worn oilskin coat dripping slightly.",
  "dripping, silence", "slow push-in to the coat hooks, rack focus to the remaining coat.")
k(28, "Biri yağmurluksuz çıkmış",
  "Close-up: a hand touches the remaining oilskin coat on its hook, then the camera turns toward the open door and the storm outside.",
  "wind, eerie strings", "macro close-up, then slow pan to the doorway.")
k(29, "Kayıt defteri 13 Aralık'a kadar",
  "An old leather lighthouse logbook open on a desk under a brass oil lamp, handwritten columns (unreadable) that stop halfway down the page.",
  "page turning, lamp hiss", "top-down slow push-in to where the writing stops.")
k(30, "Yazı tahtasındaki son notlar",
  "A small slate board on the lighthouse wall with chalk notes (unreadable), the last line trailing off; chalk lies on the shelf below.",
  "silence, wind", "slow push-in, rack focus to the chalk.")
# Batı İskelesi
k(32, "Müfettiş batı iskelesini inceliyor",
  "A superintendent in a dark coat and bowler hat walks down to the west landing of the island, looking at the damage with a notebook.",
  "waves, wind", "tracking shot following him down the path.")
k(33, "Gördükleri inanılmaz",
  "The superintendent stops and lowers his notebook in shock, staring at the wrecked landing far below the cliff top.",
  "dramatic strings, waves", "slow dolly-zoom on his face.")
k(34, "30 metre yüksekteki sandık parçalanmış",
  "High on the cliff above the sea, a broken wooden equipment box lies smashed open, ropes and tools scattered across the rocks.",
  "wind, rope flapping", "slow crane down from the cliff top to the broken box, revealing the great height above the sea.")
k(35, "Bükülmüş demir korkuluklar, yerinden oynamış kaya",
  "Twisted bent iron railings along the landing steps and a huge boulder pushed out of its place onto the path.",
  "metal creaking, waves", "slow lateral dolly along the bent railings to the boulder.")
k(36, "Bekçiler malzemeleri korumak için dışarı çıkıyor",
  f"Reconstruction in the afternoon storm: {BEKCILER}, two in oilskin coats, hurry down the steps to the west landing to secure ropes and the equipment box as waves crash.",
  "storm, waves, tense drums", "tracking shot from behind them down the steps.")
k(37, "Beklenmedik dev dalga (an gösterilmez)",
  "A gigantic wave rises from the sea and towers over the empty west landing, blocking out the grey sky; the camera does not show any people.",
  "deep roar, wind", "low-angle slow-motion shot as the wave rises, then the screen fills with white spray.")
k(38, "Yağmurluğunu almadan yardıma koşan bekçi",
  "Reconstruction: the mustached keeper without a coat, in his shirt sleeves, runs out of the lighthouse door into the storm toward the landing, shouting silently.",
  "storm, running footsteps, emotional music", "tracking shot running beside him, then he disappears into the rain.")
# Efsaneler
k(39, "Hikâye efsaneye dönüşüyor: hikâye anlatıcısı",
  "In a cozy Scottish pub, an old storyteller tells the tale to fascinated listeners by the fire, the dark lighthouse painting on the wall behind him.",
  "fire, murmurs, fiddle music", "slow push-in through the listeners to the storyteller.", yer="A Scottish pub in the 1910s.")
k(40, "Şiirdeki yarım yemek ve devrilmiş sandalye",
  "A dreamy imagined scene: the lighthouse kitchen with a half-eaten meal on the table and one chair knocked over, lit eerily, slowly fading like a page of an old poetry book.",
  "soft eerie music, page turning", "slow push-in, the image softly fading.")
k(41, "Deniz canavarı, casuslar, hayalet gemi",
  "In the stormy sea near the island, a huge dark sea serpent shape moves under the waves, then the mist forms a ghostly sailing ship with glowing lanterns that fades away (dreamlike, not scary).",
  "eerie choir, waves", "slow crane following the shape across the waves into the mist.")
k(42, "Resmi raporlarda böyle bir şey yok",
  "A government office in 1901: a neat official report bound with ribbon lies on a desk next to a magnifying glass (no readable text); rain on the window.",
  "clock ticking, rain", "slow top-down push-in to the report.", yer="Edinburgh, 1901.")
k(43, "Kesin açıklama yok: fırtınada fener",
  "The lighthouse stands alone on the island at dusk with storm clouds swirling around it, its beam starting to sweep again.",
  "wind, haunting music", "slow aerial orbit around the lighthouse.")
# Bugün
k(44, "Bugün: otomatik fener, ıssız ada",
  "Present day at sunset: the white lighthouse on the green island with modern solar panels, its light turning automatically, no people anywhere, only puffins on the grass.",
  "wind, seabirds", "slow drone flight circling the lighthouse.")
k(45, "Rüzgâr, dalgalar ve deniz kuşları",
  "Thousands of seabirds soar over the waves and cliffs of the island in golden evening light.",
  "seabirds, waves, wind", "slow-motion low tracking shot among the flying birds.")
k(46, "Final: dönen fener ışığı ve üç silüet",
  "Night: the lighthouse beam sweeps across the dark sea; for a moment, three faint silhouettes of keepers in caps appear at the top of the stone steps looking out to sea, then fade into the mist.",
  "soft final chord, wind, waves", "slow majestic crane rising from the steps to the lighthouse beam and the stars.")

CIZIM = {8: "kart: Aralık 1899", 26: "kart: dikkat çekici ayrıntı (yağmurluk ikonu)", 31: "kart: 15 Aralık, öğleden sonra"}

if __name__ == "__main__":
    out = ["# Flannan Adaları Deniz Feneri — Veo prompt'ları (fırtınalı gotik sinema)\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla yükle (`F01.mp4`, `F02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. Fotoğraf değil, hepsi video olsun. "
           "Bekçilerin kaybolduğu an hiçbir sahnede gösterilmiyor.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        out.append(f"## F{n:02d} · {'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 47) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip, eksik:", eksik)
