"""Şeytanın Ayak İzleri (1855) — Veo prompt listesi (promptlar.md üretir). Gotik, karanlık, gizemli sinema dili."""
STYLE = ("Style: premium hand-drawn 2D animated feature film with a dark gothic mood, thick clean black outlines, "
         "painterly colors with soft cel shading, expressive faces, richly detailed painted backgrounds. Gothic "
         "cinematography: cold moonlit blue-grey night palette contrasted with warm orange lantern and candle light, "
         "long dramatic shadows, drifting mist, falling snow, bare twisted trees, wrought-iron fences, crows, deep "
         "foreground-midground-background layering, subtle film grain, smooth professional camera movement like a "
         "crane, Steadicam or dolly on a big film set. Mysterious and atmospheric, not gory: no blood, no monsters "
         "shown, the creature that made the tracks is NEVER visible. Smooth natural character animation, people never "
         "glide or slide, one continuous shot with no scene cuts, the place never changes, 16:9. No text, no "
         "subtitles, no dialogue, no speech, no logos, no flags.")
DEVON = ("A small English town in Devon in February 1855: stone and whitewashed cottages with slate and thatched roofs, "
         "a gothic church tower, narrow lanes, garden walls; people wear 1850s Victorian clothing.")
IZ = ("a single straight line of small U-shaped hoof-like prints in fresh snow, each about 10 cm long, evenly spaced "
      "one directly in front of the other")
MODERN = {38, 44}
B = []


def k(cumle, ozet, p, ses, kamera, yer=DEVON):
    if cumle in MODERN:
        B.append((cumle, ozet, "IMPORTANT: hand-drawn 2D cartoon animation, NOT photorealistic, NOT live action, all "
                               f"people are cartoon characters. {p} Camera: {kamera} Sound: {ses}. {STYLE}"))
    else:
        B.append((cumle, ozet, f"{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA: ay ışığında çatının üstünden geçen izler",
  f"Night, full moon behind thin clouds: {IZ} runs up a snow-covered sloping cottage roof, over the ridge and down the other side; a crow on the chimney takes off.",
  "wind, crow caw, low eerie strings", "slow crane rising along the line of prints up the roof and over the ridge, revealing the moonlit sleeping town.")
k(0, "KANCA 2: duvarın üstünde ilerleyen izler, fener ışığı",
  f"A man in a Victorian coat raises a lantern at night and freezes: {IZ} goes straight up a high stone garden wall and continues along the narrow snowy top of the wall into the darkness.",
  "lantern creak, heartbeat-like drum", "low-angle dolly-in past the man's shoulder toward the wall, rack focus from his face to the prints.")
# Kar Gecesi
k(1, "Şubat 1855, Devon: sisli kıyı kasabaları",
  "Dusk in February 1855: a misty coastline of Devon with small towns along a wide river estuary, church towers rising above the fog, dark clouds gathering.",
  "sea wind, distant church bell", "majestic slow aerial drone approach over the estuary toward the town.")
k(2, "Taş evler, kilise kulesi, dar sokaklar",
  "A narrow lane between stone cottages with glowing windows, a gothic church tower at the end, gas-less oil lamps, a black cat crossing.",
  "footsteps fading, wind", "slow Steadicam glide down the lane toward the church tower.")
k(3, "Yoğun kar yağıyor",
  "Heavy snow begins to fall over the town square; a few people hurry home holding their hats, shutters close one by one.",
  "wind, shutters closing, muffled steps", "slow crane down from the church tower into the square.")
k(4, "Her yer bembeyaz, kasaba uyuyor",
  "Late night: the whole town is covered in thick untouched white snow, windows go dark one after another, total silence under the moon.",
  "deep silence, soft wind", "high locked-off wide shot, very slow push-in.")
k(5, "Karanlıkta bir şey dolaşıyor (görünmüyor)",
  "Inside a dark cottage bedroom, a little girl wakes up and looks toward the frosted window; outside, a faint shadow passes quickly across the moonlit snow (the shape is not visible).",
  "soft crunch of snow outside, eerie hum", "slow push-in on the girl's face, rack focus to the window.")
# Sabah
k(6, "9 Şubat sabahı: kapıyı açan adam",
  "Cold grey morning: a man in a nightcap and coat opens his cottage door, yawning, then stops and stares down at the snow in shock.",
  "door creak, morning birds", "camera outside looking in at the door, slow pull-back as he steps out.")
k(7, "Karda nal şeklinde izler",
  f"Close-up on fresh snow in the grey morning light: {IZ} passing right by a cottage doorstep.",
  "eerie strings, wind", "low ground-level tracking shot along the prints, shallow depth of field.")
k(9, "Tek sıra: bir ayak diğerinin önünde",
  f"Top-down view: {IZ} crossing a snowy garden in a perfectly straight line; a curious villager walks beside it, his own footprints zig-zagging next to it.",
  "crunching snow", "high top-down crane shot slowly following the line.")
k(10, "İzler nereye gidiyor? Takip eden köylüler",
  f"A small group of villagers in Victorian winter clothes slowly follows {IZ} down a lane, pointing ahead, breath steaming in the cold.",
  "whispers, crunching steps, suspense", "slow tracking shot from behind the group.")
# İmkânsız Yol
k(11, "İzler yüksek duvarın üstünden geçiyor",
  f"Morning: {IZ} reaches a tall stone wall, continues straight along the snow on the narrow top of the wall; villagers stand below staring up, mouths open.",
  "wind, gasps", "low-angle crane rising up the wall to the top to follow the prints.")
k(12, "Çatıya çıkıp öbür taraftan iniyor",
  f"{IZ} leads up the steep snowy roof of a two-storey house, over the ridge and down the other side; a villager on a ladder looks over the roof edge in disbelief.",
  "wind, ladder creak", "smooth crane move over the roof ridge following the prints.")
k(13, "Samanlık ve damlar",
  f"{IZ} goes up and over the top of a snow-covered haystack and across a low barn roof; a farmer drops his pitchfork.",
  "farm sounds, wind", "slow lateral dolly along the haystack and barn.")
k(14, "Borunun bir ucundan girip öbüründen çıkıyor",
  f"Close-up: {IZ} ends at one end of a narrow drainage pipe lying in the snow and continues from the other end of the pipe; a villager crouches and peers into the pipe with a candle.",
  "dripping, eerie hum", "macro close-up, rack focus from the pipe opening to the villager's eye.")
k(15, "Sadece bir kasaba değil: komşu kasaba",
  f"A rider on horseback arrives at another snowy Devon village and sees {IZ} on the road there too, villagers already gathered around it.",
  "hooves, worried murmurs", "wide shot, slow push-in toward the group.")
k(17, "Kasabadan kasabaya uzanan iz (havadan)",
  f"Aerial view of the snowy Devon countryside at dawn: {IZ} stretches across fields, lanes, hedges and villages as far as the eye can see.",
  "wind, rising strings", "high aerial tracking shot following the endless line over the landscape.")
k(18, "Exe Nehri'nin iki yakasında",
  f"A wide grey river estuary between two snowy banks with small towns on each side; on both shores, {IZ} comes down to the water's edge.",
  "river lapping, gulls", "slow aerial pan from one riverbank across the water to the other.")
k(19, "Hepsi tek gecede",
  "Time-lapse of one night over the snowy town: the moon crosses the sky, shadows move, and by dawn a line of prints has appeared across the untouched snow (the maker is never seen).",
  "ticking clock, eerie music", "locked-off high wide time-lapse.")
# Korku
k(20, "Korku yayılıyor: fısıldaşan kadınlar",
  "Women in shawls whisper anxiously at a market stall, glancing over their shoulders; children are pulled inside by their mothers.",
  "anxious whispers, wind", "slow lateral dolly along the worried faces.")
k(21, "İki ayaklı, nallı bir varlık mı?",
  "In a candle-lit tavern, villagers gather around a table where an old man draws a hoof-print shape in spilled flour with his finger; their faces are lit from below by candles.",
  "fire crackle, murmurs", "slow push-in over the shoulders to the drawing.")
k(22, "Şeytanın ayak izleri! (kilise, vaiz)",
  "Inside a dim gothic church, a stern vicar points toward the frosted window while frightened villagers in the pews make the sign of the cross.",
  "organ drone, murmurs", "slow crane down from the vaulted ceiling to the congregation.")
k(23, "Geceleri dışarı çıkmaktan korkan köylüler",
  "Night: a family bolts their door, nails a horseshoe above it and peeks through the shutters at the moonlit snowy street.",
  "bolt sliding, wind howling", "slow push-in from outside toward the window with peeking eyes.")
k(24, "Sopalar ve tüfeklerle izlerin peşinde",
  f"A group of villagers with lanterns, sticks and old muskets follows {IZ} through a misty snowy forest at dusk.",
  "crunching steps, owl hoot, tense drums", "Steadicam following behind the group through the trees.")
k(25, "İzlerin sonunda hiçbir şey yok",
  "The armed villagers stop in a misty clearing where the line of prints simply ends in the middle of untouched snow; they look around, confused and scared.",
  "silence, wind", "slow 360-degree orbit around the confused group.")
# Gazeteler
k(26, "Haber Londra'ya ulaşıyor",
  "Victorian London: a newsboy waves newspapers on a foggy street corner, people crowd around to buy them (no readable text).",
  "street noise, carriage wheels", "slow push-in to the newsboy.", yer="London in February 1855, foggy streets, Victorian clothing.")
k(27, "Gazeteler gizemi yazıyor: matbaa",
  "A Victorian printing press room: workers pull freshly printed pages with an illustration of hoof prints in snow (no readable text).",
  "printing press clatter", "slow lateral dolly along the press.", yer="London in 1855.")
k(28, "Okuyucular mektuplar yağdırıyor",
  "A newspaper editor's office buried in piles of letters; a clerk opens letter after letter while more fall from a mail bag.",
  "paper rustling", "slow crane down over the mountain of letters to the clerk.", yer="London in 1855.")
k(29, "Herkesin bir açıklaması var: kulüpte tartışma",
  "Gentlemen in top hats argue in a smoky Victorian gentlemen's club, waving newspapers and pointing at a hoof-print sketch (no readable text).",
  "heated murmurs, clock ticking", "slow orbit around the arguing gentlemen.", yer="London in 1855.")
# Açıklamalar
k(30, "Rahip: kaçmış kangurular!",
  "A kindly Victorian vicar explains with a smile, and the image of two kangaroos hopping through a snowy English village appears in a thought-bubble-like soft vignette behind him; villagers look puzzled.",
  "light curious music", "slow push-in on the vicar.")
k(31, "Doğa bilimci: porsuk izi",
  "A serious Victorian naturalist with sideburns examines a print with a magnifying glass, then holds up a drawing of a badger; a badger peeks from a snowy hedge.",
  "pages, soft music", "macro close-up on the magnifying glass, rack focus to the badger.")
k(32, "Fareler, su samurları, kuşlar, eşekler",
  "A comic parade in the snowy village: a wood mouse hopping, an otter sliding, a bird hopping and a confused donkey, each leaving different tracks, while villagers compare them.",
  "playful music", "slow lateral tracking shot along the animals.")
k(34, "Tersaneden kaçan deney balonu, zincirler",
  "Night: a large dark experimental gas balloon drifts low over the snowy roofs, a long iron chain dangling beneath it and lightly touching the snow on the rooftops.",
  "creaking ropes, wind", "slow crane following the drifting balloon over the roofs.")
k(35, "Büyük bir şaka mı?",
  "Two mischievous young men in Victorian clothes with lanterns sneak through the snowy village at night holding a strange wooden stick with a horseshoe shape at the end, giggling.",
  "muffled giggles, wind", "low tracking shot behind them.")
k(36, "Hiçbir hayvan duvarlarda böyle yürüyemez",
  f"A puzzled villager compares a badger's messy zig-zag tracks on the ground with {IZ} running perfectly straight along the top of a wall.",
  "eerie strings", "slow tilt from the ground tracks up to the wall top.")
k(37, "Hiçbir şakacı tek gecede bu kadar yürüyemez",
  "The two young pranksters stand exhausted and panting in the snow at dawn, looking at the endless line of prints stretching far over the hills ahead of them.",
  "panting, wind", "slow crane up from the pranksters to reveal the huge distance.")
# Gerçek mi, Efsane mi?
k(38, "Bugün araştırmacılar: arşivde eski çizimler",
  "Present day: a researcher in a quiet archive studies old 1855 newspaper illustrations of hoof prints under a desk lamp, comparing them with modern photos of animal tracks.",
  "page turning, soft music", "slow push-in over her shoulder.")
k(39, "Korku büyüyor, izler birleşiyor",
  "Night in 1855: villagers with lanterns point excitedly at different kinds of tracks in the snow, and their long shadows on the walls merge into one huge horned shadow.",
  "eerie choir, murmurs", "slow pull-back revealing the merging shadows on the wall.")
k(40, "Birçok iz, tek bir efsane",
  "An old storyteller by a fireplace tells the tale to wide-eyed children; the smoke from the fire forms the shape of a line of hoof prints in the air.",
  "fire crackle, soft mysterious music", "slow push-in to the children's faces.")
k(41, "O sabah gördüklerini kimse açıklayamadı",
  f"Morning: a lone villager stands at the end of {IZ} at the edge of a frozen field, looking at the horizon in silence.",
  "wind, solitary bell", "slow crane up and away from the lonely figure.")
# Bugün
k(43, "Hâlâ çözülemeyen gizem: eski kitap ve çizim",
  "An old leather book of mysteries lies open on a desk by candlelight, showing a Victorian engraving of hoof prints in snow (no readable text); snowflakes drift past the window.",
  "candle flicker, wind", "slow push-in to the engraving.")
k(44, "Bugün kar yağınca pencereden bakanlar",
  "Present day: a cozy Devon cottage at night in falling snow; a child in pajamas presses her nose to the window and looks out at the untouched snow in the garden.",
  "soft wind, distant church bell", "slow push-in from outside toward the lit window.")
k(45, "Final: ay ışığında karda kaybolan izler",
  f"Night, falling snow under the full moon: {IZ} leads away from the sleeping town toward the dark misty hills and slowly disappears into the darkness.",
  "eerie final chord, wind", "slow majestic crane rising above the town as the line vanishes into the mist.")

CIZIM = {8: "kart: 10 cm", 16: "kart: harita (Exmouth, Topsham, Lympstone, Dawlish, Teignmouth)", 33: "kart: balon fikri?",
         42: "kart: 170 yıl"}

if __name__ == "__main__":
    out = ["# Şeytanın Ayak İzleri — Veo prompt'ları (gotik, karanlık sinema çekimi)\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla yükle (`S01.mp4`, `S02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. Fotoğraf değil, hepsi video olsun. "
           "İzleri bırakan yaratık hiçbir sahnede görünmemeli.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        out.append(f"## S{n:02d} · {'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 46) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip, eksik:", eksik)
