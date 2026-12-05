"""Kaspar Hauser (1828) — Veo prompt listesi (promptlar.md üretir). Gotik, sisli, mum ışıklı sinema dili."""
STYLE = ("Style: premium hand-drawn 2D animated feature film with a dark gothic mood, thick clean black outlines, "
         "painterly colors with soft cel shading, expressive faces, richly detailed painted backgrounds. Gothic "
         "cinematography: cold blue-grey shadows contrasted with warm candle and lantern light, single beams of light "
         "in darkness, drifting mist, long shadows, deep foreground-midground-background layering, subtle film grain, "
         "smooth professional camera movement like a crane, Steadicam or dolly on a big film set. Mysterious and "
         "melancholic, not gory: no blood, no wounds shown, no violence shown, the faceless man is only ever a dark "
         "silhouette or shadow. Smooth natural character animation, people never glide or slide, one continuous shot "
         "with no scene cuts, the place never changes, 16:9. No text, no subtitles, no dialogue, no speech, no logos.")
NUR = ("Nuremberg, Germany, in 1828: medieval half-timbered houses, steep roofs, Gothic church spires, a castle with "
       "round stone towers on a hill, cobbled squares; people wear 1820s German Biedermeier clothing.")
KASPAR = ("a pale 16-year-old boy with messy light-brown hair and big wondering eyes, wearing a worn grey jacket, "
          "oversized trousers and old boots")
GOLGE = "a tall faceless man in a long dark cloak and wide hat, seen only as a black silhouette, his face never visible"
MODERN = {44}
B = []


def k(cumle, ozet, p, ses, kamera, yer=NUR):
    if cumle in MODERN:
        B.append((cumle, ozet, "IMPORTANT: hand-drawn 2D cartoon animation, NOT photorealistic, NOT live action, all "
                               f"people are cartoon characters. {p} Camera: {kamera} Sound: {ses}. {STYLE}"))
    else:
        B.append((cumle, ozet, f"{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA: meydanda sendeleyen çocuk, elinde zarf",
  f"Misty morning in an empty medieval square: {KASPAR} staggers forward awkwardly as if learning to walk, holding a sealed letter out in front of him, squinting at the light.",
  "church bells far away, wind, eerie strings", "low-angle slow dolly toward him through the mist, ending on his confused face.")
k(0, "KANCA 2: karanlık odada tek ışık huzmesi",
  f"A tiny dark cell with straw on the floor; a single thin beam of light falls through a crack onto {KASPAR} sitting alone, holding a small wooden toy horse.",
  "dripping water, low drone", "very slow push-in through the darkness toward the light beam.", yer="A dark cell in 1820s Germany.")
# Meydandaki Yabancı
k(1, "26 Mayıs 1828, Nürnberg (havadan)",
  "Dawn over Nuremberg: mist rising between half-timbered houses, the castle towers on the hill catching the first light, church spires above the roofs.",
  "birds, distant bells", "majestic aerial crane descending over the roofs toward a square.")
k(2, "Bayram günü, boş sokaklar",
  "Quiet holiday morning: empty cobbled streets, closed shutters, a cat on a doorstep, a single church bell ringing.",
  "single bell, wind", "slow Steadicam glide down the empty street.")
k(3, "Kunduracı tuhaf genci fark ediyor",
  f"A shoemaker in an apron and cap stands at his shop door and frowns curiously at {KASPAR} wobbling across the square.",
  "footsteps, wind", "over-the-shoulder shot from behind the shoemaker, rack focus to the boy.")
k(4, "Sendeleyerek yürüyor, adım atmayı yeni öğreniyor gibi",
  f"Close tracking shot of {KASPAR}'s feet in old boots stumbling on the cobblestones, then up to his face full of effort and confusion.",
  "uneven footsteps", "low tracking shot from feet tilting up to face.")
k(5, "Elinde zarf, aynı cümleyi tekrarlıyor",
  f"{KASPAR} holds out a sealed letter to the shoemaker with both hands, moving his lips slowly as if repeating the same words.",
  "soft murmur without words, eerie strings", "slow push-in between them, shallow depth of field.")
k(6, "Süvari olmak istiyorum: babasının hayali",
  f"{KASPAR} looks up dreamily as a soft vision of a proud cavalry soldier on a white horse in an 1820s uniform appears in the misty sky above the roofs.",
  "distant hooves, soft music", "slow crane up from the boy's face to the vision in the mist.")
# Gizemli Mektup
k(7, "Zarf, süvari yüzbaşısına yazılmış",
  "A cavalry captain in an 1820s uniform with sideburns receives the sealed letter at the door of his house, looking puzzled at the boy in front of him.",
  "door creak, horse snort", "slow push-in on the letter changing hands.")
k(8, "İmzasız mektup",
  "Close-up by candlelight: the captain unfolds an old yellowed letter with shaky handwriting (unreadable) and no signature at the bottom.",
  "paper rustle, candle flicker", "macro tracking shot down the letter to the empty space where a signature should be.")
k(9, "Bebekken bırakılmış, hiç dışarı çıkarılmamış",
  "Flashback in sepia tones: a mysterious cloaked figure leaves a wrapped baby basket at the door of a lonely farmhouse at night in the rain.",
  "rain, distant thunder", "slow crane down to the basket.", yer="Rural Germany in 1812.")
k(10, "Soğuk cümle: yüzbaşının şaşkın yüzü",
  "The captain lowers the letter slowly, his face turning pale and shocked in the candlelight, the boy waiting quietly in the doorway behind him.",
  "heartbeat drum, silence", "slow dolly-zoom on the captain's face.")
k(12, "Polise götürüyor",
  f"The captain walks {KASPAR} through a narrow lane to a stone police station with a lantern over the door.",
  "footsteps, wind", "tracking shot from behind them.")
# Karanlıktan Gelen Çocuk
k(13, "Karakolda sorular: 'Bilmiyorum'",
  f"Inside a dim police station, officers in uniforms ask questions while {KASPAR} sits on a bench shaking his head slowly with an empty look.",
  "murmurs, clock ticking", "slow orbit around the bench.")
k(14, "Eline kalem veriliyor",
  f"An officer places a quill pen and paper in front of {KASPAR}; the boy looks at the pen curiously, then grips it awkwardly.",
  "pen tapping, suspense", "close-up on hands, rack focus to his face.")
k(15, "İki kelime yazıyor (okunmaz)",
  f"{KASPAR} slowly writes two words in careful handwriting (unreadable) while the officers lean in, astonished.",
  "quill scratching, gasps", "top-down slow push-in to the paper, then tilt up to the faces.")
k(16, "Kale kulesindeki oda",
  "Night: a round medieval stone tower of the city walls with a single lit window high up, mist around its base.",
  "wind, owl hoot", "slow crane up the tower to the lit window.")
k(17, "Gardiyan tuhaflığı fark ediyor",
  f"A kindly jailer with a lantern peeks through a small door window at {KASPAR}, who sits motionless on the floor staring at the wall.",
  "keys jingling, silence", "over-the-shoulder shot through the small window.")
k(18, "Sadece ekmek ve su",
  f"{KASPAR} happily eats dry bread and drinks water, then pushes away a plate of meat and a cup of milk with a sick face while the jailer looks surprised.",
  "plate sliding, gentle music", "slow lateral dolly across the table.")
k(19, "Gün ışığından kaçıyor, karanlıkta görüyor",
  f"{KASPAR} covers his eyes and turns away from a bright sunlit window, then in a dark corner he easily picks up a tiny button from the floor.",
  "soft whoosh", "slow pan from the bright window to the dark corner.")
k(20, "Mum alevine elini uzatıyor",
  f"Extreme close-up: {KASPAR} sees a candle flame for the first time, his eyes shining with wonder, and slowly reaches out his fingers toward it; the jailer gently pulls his hand back.",
  "candle crackle, gentle music", "macro close-up with shallow depth of field, rack focus from flame to his eyes.")
# Karanlık Oda
k(21, "Konuşmayı öğreniyor, hikâyesini anlatıyor",
  f"By a warm fireplace, {KASPAR} sits with a notebook and speaks hesitantly to a listening teacher, gesturing with his hands.",
  "fire crackle, soft voices without words", "slow push-in to the boy's face.")
k(22, "Küçük, karanlık oda",
  f"A tiny low cell with bare stone walls and a straw floor, completely dark except one beam of light; {KASPAR} as a small child sits alone in the middle.",
  "dripping, low drone", "slow 360-degree orbit around the child in darkness.", yer="A dark cell in 1810s Germany.")
k(23, "Samanlarda uyuyor, ekmek ve su",
  f"{KASPAR} as a small child wakes up on straw and finds a loaf of bread and a jug of water placed beside him, looking around the dark cell.",
  "straw rustle, soft drone", "slow top-down crane rotating down to the child.", yer="A dark cell in 1810s Germany.")
k(24, "Tek oyuncak: iki tahta at",
  "Close-up in a dark cell: two small carved wooden toy horses on the straw floor, lit by a thin beam of dusty light; a child's hand gently moves one.",
  "wood tapping, music box notes", "macro tracking shot, shallow depth of field.", yer="A dark cell in 1810s Germany.")
k(25, "Hiç insan yüzü görmemiş",
  f"{KASPAR} as a child stares at his own faint reflection in a small puddle of water on the cell floor, touching it with curiosity.",
  "water drip, soft music", "slow push-in over his shoulder to the reflection.", yer="A dark cell in 1810s Germany.")
k(26, "Yüzsüz adam yazmayı öğretiyor",
  f"In the dark cell, {GOLGE} kneels behind {KASPAR} and guides the boy's hand to write on a small slate with chalk; only the boy's face is lit.",
  "chalk scratching, eerie strings", "slow low-angle push-in, the man stays in deep shadow.", yer="A dark cell in 1820s Germany.")
k(27, "Dışarı çıkarıp şehrin yakınında bırakıyor",
  f"Dawn on a hill outside Nuremberg: {GOLGE} leads {KASPAR} by the arm, points toward the misty city below, then turns and disappears into the fog.",
  "wind, footsteps fading", "wide shot from behind, slow crane up revealing the city.", yer="A hill outside Nuremberg in 1828.")
# Şehrin Sırrı
k(28, "Avrupa'nın çocuğu: herkes onu konuşuyor",
  f"An elegant salon full of curious ladies and gentlemen in 1820s fashion crowding around {KASPAR}, who shyly stands in a new suit.",
  "chatter, piano", "slow Steadicam through the crowd toward the boy.")
k(29, "Okuma, yazma, resim öğreniyor",
  f"{KASPAR} in a cozy study draws a flower with colored pencils while his kind teacher with glasses smiles beside him.",
  "pencil sketching, birds", "slow lateral dolly along the desk to the drawing.")
k(30, "1829: evde yaralı bulunuyor (kan yok)",
  f"Night: the teacher with a candle finds {KASPAR} sitting frightened on the cellar steps, holding a cloth to his forehead (no blood visible).",
  "creaking stairs, tense music", "slow push-in down the dark stairs.")
k(31, "Yüzü kapalı adam (gölge)",
  f"On the wall of a dark hallway, the shadow of {GOLGE} with a hooded face passes and disappears.",
  "footsteps, eerie whoosh", "locked-off shot of the wall, then slow push-in after the shadow is gone.")
k(32, "Kimse o adamı bulamadı",
  "Night: town guards with lanterns search misty alleys and a garden, finding nothing; one guard shrugs.",
  "footsteps, dogs barking far away", "high crane shot over the searching lanterns.")
k(33, "Söylenti yayılıyor",
  "In a busy tavern, people whisper to each other behind their hands, glancing at a sketched portrait of the boy pinned on the wall (no readable text).",
  "whispers, mugs clinking", "slow dolly along the whispering faces.")
k(34, "Baden hanedanının kayıp prensi mi?",
  "A grand palace hall of a German royal court with tall candles; a royal cradle stands empty under a velvet canopy, curtains moving in a draft.",
  "eerie choir, wind", "slow push-in toward the empty cradle.", yer="A German royal palace in 1812.")
k(35, "Kimliğini saklamak için karanlıkta mı tutuldu?",
  f"A slow transition in one shot: the royal crown on a velvet cushion in candlelight, then the camera moves through a dark doorway into the small straw cell where {KASPAR} as a child sits alone.",
  "deep drone, heartbeat", "slow continuous dolly from the crown through the door into the dark cell.", yer="A German palace and a dark cell, 1810s.")
# Son Kış
k(36, "İngiliz lord ve Ansbach",
  f"An elegant English lord in a top hat and fur collar escorts {KASPAR} from a carriage into a quiet small German town with a church and a baroque palace garden.",
  "carriage wheels, horses", "slow crane down to the carriage.", yer="Ansbach, Germany, in the early 1830s, winter.")
k(37, "14 Aralık 1833: karlı parktan koşarak geliyor",
  f"Snowy winter afternoon: {KASPAR} runs out of a snow-covered baroque palace garden, clutching his coat, stumbling toward a house, his face frightened (no blood).",
  "running in snow, wind, tense strings", "tracking shot running alongside him.", yer="Ansbach, December 1833.")
k(38, "Yabancının onu parka çağırması",
  f"In the snowy garden near a frozen fountain, {GOLGE} stands under bare trees and beckons with one hand; snowflakes falling.",
  "wind, crows", "slow push-in on the silhouette from far away.", yer="Ansbach palace garden, December 1833.")
k(39, "Karda küçük kese ve ayna yazısı",
  "Close-up: a small violet silk purse lying in the snow; a gloved hand opens it and pulls out a tiny folded note written in mirror writing (unreadable), reflected in a hand mirror.",
  "wind, paper rustle", "macro close-up, rack focus from the purse to the mirror.", yer="Ansbach palace garden, December 1833.")
k(40, "Üç gün sonra: sönen mum",
  "A quiet room at night with a single candle on a windowsill; snow falls outside; the candle flame slowly goes out and a thin line of smoke rises.",
  "soft wind, sad music", "very slow push-in to the candle.", yer="Ansbach, December 1833.")
k(41, "Cinayet mi, kendisi mi? İkiye bölünen kasaba",
  "Townspeople in a snowy square split into two groups arguing, some pointing at the garden, others shaking their heads.",
  "murmurs, wind", "slow lateral dolly between the two groups.", yer="Ansbach, December 1833.")
k(43, "200 yıl süren tartışma: zamanın akışı",
  "Time-lapse in one shot: a quiet churchyard with a simple stone gravestone (no readable text) through changing seasons and years, trees growing, snow and flowers alternating.",
  "time whoosh, soft music", "locked-off wide time-lapse with a very slow push-in.", yer="Ansbach churchyard over two centuries.")
k(44, "Saç tellerinin DNA'sı: laboratuvar",
  "Present day: a geneticist in a white coat and gloves carefully places a few old hair strands from a small historic envelope under a microscope; a glowing DNA helix rotates on a screen (no readable text).",
  "lab hum, soft electronic pulse", "slow push-in from the hair to the screen.")
k(46, "Prens efsanesi çöküyor",
  "The royal crown on a velvet cushion in an empty dark hall slowly fades into dust and drifting golden particles in the candlelight.",
  "soft shimmering sound, wind", "slow push-in as the crown dissolves.", yer="A German royal palace hall.")
k(47, "Final: karanlık odada tek ışık, cevapsız soru",
  f"{KASPAR} stands in the doorway of the dark cell, looking back over his shoulder toward the light outside; the camera slowly pulls back into total darkness.",
  "music box notes fading, wind", "slow pull-back through the darkness until only the small lit doorway remains.", yer="A dark cell in 1820s Germany.")

CIZIM = {11: "kart: Kaspar · 1812", 42: "kart: mezar taşı sözü", 45: "kart: 2024 DNA"}

if __name__ == "__main__":
    out = ["# Kaspar Hauser — Veo prompt'ları (gotik sinema çekimi)\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla yükle (`K01.mp4`, `K02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. Fotoğraf değil, hepsi video olsun. "
           "Yüzü görünmeyen adam her zaman sadece gölge/silüet; kan ve şiddet yok.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        out.append(f"## K{n:02d} · {'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 48) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip, eksik:", eksik)
