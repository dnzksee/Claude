"""İlk Türk Futbol Takımı (Siyah Çoraplılar) — Veo prompt listesi (promptlar.md üretir). Gotik dönem sineması."""
STYLE = ("Style: premium hand-drawn 2D animated feature film, thick clean black outlines, painterly colors with soft cel "
         "shading, expressive faces, richly detailed painted backgrounds. Hollywood period-drama cinematography with a "
         "gothic mood: cold blue-grey mist and gas-lamp light in the early scenes, warm golden light when freedom comes, "
         "long shadows, volumetric light rays, deep foreground-midground-background layering, subtle film grain, smooth "
         "professional camera movement like a crane, Steadicam or dolly on a big film set. Smooth natural character "
         "animation, people never glide or slide, there is only ONE football in the scene unless stated otherwise, it keeps exactly the same realistic size (about 22 cm, smaller than a person's head) from the first to the last frame, never grows, never shrinks, never duplicates, never floats, it obeys gravity and rolls and bounces realistically, one continuous shot with no "
         "scene cuts, the place never changes, 16:9. Family-friendly: no blood, no violence shown. No text, no "
         "subtitles, no dialogue, no speech, no logos, no flags, no team crests.")
IST = ("Istanbul around 1900: Kadıköy and Moda with wooden Ottoman houses with bay windows, gas street lamps, cobbled "
       "streets, mosques and minarets, the Bosphorus with steamships; Ottoman men wear red fezzes and frock coats.")
FUAD = ("a determined young Ottoman Turkish man of about 20 with a thin mustache and dark hair, wearing a red fez, a dark "
        "frock coat and a white shirt")
RESAT = "his cheerful friend of the same age with round spectacles, a red fez and a grey jacket"
TAKIM = ("young Ottoman Turkish men in white long-sleeved football shirts, dark knee-length shorts and long black "
         "stockings, with old leather football boots")
HAFIYE = ("a sinister secret agent in a long dark coat and red fez, half-hidden in shadows, only his watching eyes and "
          "moustache visible")
INGILIZ = "British players around 1900 in white shirts, long dark shorts and striped socks, some with moustaches"
TOP = "an old brown leather football with laces"
OGRENCI = ("Ottoman lycée students of 1905, about 16 years old, in dark school jackets with brass buttons and red fezzes; "
           "their leader is a bright confident boy with neat dark hair")
B = []


def k(cumle, ozet, p, ses, kamera, yer=IST):
    B.append((cumle, ozet, f"{p} {yer} Camera: {kamera} Sound: {ses}. {STYLE}"))


# KANCA
k(0, "KANCA: gece sisli çayırda fenerle top oynayan gençler",
  f"Night, thick mist over a grassy meadow at the edge of the town: {TAKIM} secretly kick {TOP} by the light of a few lanterns, looking around nervously.",
  "wind, muffled kicks, tense strings", "slow low-angle Steadicam glide through the mist toward the players.")
k(0, "KANCA 2: pencere arkasından gözetleyen hafiye",
  f"{HAFIYE} watches from behind the dark window of a wooden house; through the glass, tiny lantern lights move on the misty meadow.",
  "ticking clock, ominous drone", "slow push-in on his eyes, rack focus to the lights in the distance.")
# Yeni Bir Oyun
k(1, "1800'lerin sonu, İstanbul (havadan)",
  "Late 19th-century Istanbul at dawn: the silhouette of great mosques and minarets over the Golden Horn and the Bosphorus, sailing ships and steamships, mist on the water.",
  "seagulls, distant call to prayer, harbor bells", "majestic aerial crane descending over the water toward the city.")
k(2, "Limana yanaşan gemiler",
  "A busy Istanbul harbor around 1890: steamships and sailing ships dock, porters carry crates, merchants from many nations crowd the quay.",
  "ship horns, crowd, gulls", "slow lateral dolly along the busy quay.")
k(3, "İngiliz denizciler ve tuhaf oyun",
  f"British sailors in striped shirts and white caps come down a gangway laughing, one carrying {TOP} under his arm.",
  "footsteps on wood, laughter", "low-angle tracking shot from the quay.")
k(4, "Topu tekmeleyip iki direğin arasından geçirmek",
  f"On a dusty open field by the harbor, British sailors kick {TOP} between two piles of coats used as goalposts; local children watch in amazement.",
  "kicks, cheering", "slow-motion low tracking shot following the ball.")
k(5, "Bu oyunun adı futbol",
  f"Close-up: a sailor's boot kicks {TOP} high into the air; it spins against a golden evening sky.",
  "thud, crowd gasp", "slow-motion upward tilt following the ball into the sky.")
k(6, "Liman şehirlerinden yayılıyor",
  "A sweeping view of an Ottoman port city with ships arriving, small groups of foreigners playing ball on open grounds near the docks.",
  "waves, distant cheers", "aerial crane rising over the port.", yer="An Ottoman port city in the 1890s.")
k(8, "Kadıköy ve Moda çayırlarında futbol",
  f"A sunny afternoon on a wide green meadow in Moda by the sea: {INGILIZ} play a match with wooden goalposts, spectators in hats and fezzes watch from the edge.",
  "kicks, applause, sea breeze", "slow high crane over the field.")
k(9, "Sahadakiler hep aynı insanlar",
  f"Close shots of the players on the meadow: {INGILIZ} and local Greek and Armenian young men in similar kits pass the ball, laughing.",
  "kicks, shouts without words", "Steadicam weaving between the players.")
k(10, "İngilizler, Rumlar, Ermeniler, Levantenler",
  "A team photo moment on the meadow: a mixed group of foreign and Levantine players pose proudly with a ball and a small cup, a photographer under a black cloth.",
  "camera shutter, laughter", "slow push-in toward the posing group.")
k(11, "Türk gençleri uzaktan izliyor",
  f"Behind a wooden fence at the edge of the meadow, a few young Ottoman Turkish men in fezzes watch the game longingly; {FUAD} grips the fence.",
  "distant game sounds, soft melancholic music", "slow push-in from behind the fence onto his longing face.")
# Gölgedeki Yasak
k(12, "Yıldız Sarayı, gece (padişah görünmüyor)",
  "Night: a grand Ottoman palace on a wooded hill above the Bosphorus with a few lit windows, guards at the gate, mist drifting; no person is shown in close-up.",
  "wind, distant guard footsteps", "slow aerial approach toward the palace.", yer="Istanbul in the 1890s.")
k(13, "Kalabalıklara şüpheyle bakan saray",
  "Inside a dim palace office, officials in fezzes read stacks of reports by oil lamps, frowning; one marks a map of the city with ink.",
  "pages, whispers, clock ticking", "slow lateral dolly along the desk.", yer="An Ottoman palace office in the 1890s.")
k(14, "Hafiyeler şehirde dolaşıyor",
  f"Foggy night street: {HAFIYE} walks slowly under gas lamps, stops at a corner and pretends to read a newspaper while watching passers-by.",
  "footsteps, distant dog, ominous drone", "slow tracking shot from behind, then around to his eyes.")
k(15, "Bir araya gelen gençler şüphe çekiyor",
  "A small group of young men chat at a coffeehouse table at dusk; across the street, a shadowy agent writes something in a notebook.",
  "coffee cups, murmurs", "over-the-shoulder shot from behind the agent.")
k(16, "Futbol da şüpheden nasibini alıyor",
  f"From a window, {HAFIYE} watches the football meadow through a small brass telescope, frowning.",
  "distant kicks, tense strings", "over-the-shoulder shot through the window toward the field.")
k(17, "Kısa şortlar, yabancı kurallar",
  "Two stern old officials in fezzes and long robes stare in shock at players in short trousers running past them on the field.",
  "kicks, comic-tense music", "slow push-in on their shocked faces.")
k(18, "Saraya tehlikeli görünüyor",
  "A sealed report is carried through long dark palace corridors by a messenger holding a candle; shadows of arches move on the walls.",
  "echoing footsteps, ominous choir", "slow Steadicam following the messenger.", yer="An Ottoman palace at night, 1890s.")
k(19, "Hafiye takım dizilişini gizli örgüt sanıyor",
  "By candlelight, a secret agent stares at a sketch of players in formation drawn on paper, connecting the dots with ink as if it were a secret plot (no readable text).",
  "pen scratching, eerie music", "top-down slow push-in to the drawing, then up to his suspicious face.")
k(20, "Türk gençlerine kapılar kapalı",
  f"{FUAD} approaches the gate of a foreign football club; a doorman shakes his head and slowly closes the iron gate in front of him.",
  "gate creak, clang", "slow push-in through the gate bars to his disappointed face.")
k(21, "Ama bazı gençler bu oyuna âşık",
  f"At night in his small room, {FUAD} juggles a worn leather ball with his feet by candlelight, smiling, careful not to make noise.",
  "soft taps, warm music", "slow orbit around him.")
# Kadıköy'deki Gençler
k(22, "Her hafta kenardan izleyen genç",
  f"Sunday afternoon: {FUAD} sits on a grassy slope with his notebook, watching the match on the meadow and sketching player positions.",
  "distant kicks, birds", "slow crane down from the match to him.")
k(23, "İçindeki istek büyüyor",
  f"Close-up of {FUAD}'s eyes reflecting the ball flying across the field; his hand tightens into a fist.",
  "heartbeat drum, rising music", "extreme close-up with slow push-in, rack focus.")
k(24, "Karar: Türklerin de takımı olmalı",
  f"Sunset on a hill above Kadıköy: {FUAD} stands up with determination, the ball under his arm, looking at the city below.",
  "wind, heroic music", "low-angle hero shot, slow crane up.")
k(25, "Arkadaşları ve cesur gençler",
  f"In a cozy wooden house, {FUAD} and {RESAT} meet with a few young friends around a table lit by an oil lamp, shaking hands.",
  "chairs, whispers, warm music", "slow 360-degree orbit around the table.")
k(26, "Sessizce plan yapıyorlar",
  "Heads close together over a hand-drawn field plan on the table by lamplight; one young man looks nervously at the curtained window.",
  "whispers, clock ticking", "top-down crane slowly descending to the plan.")
k(27, "Takıma bir isim gerekiyor",
  f"{RESAT} paces the room thinking, tapping his chin, while the others throw out ideas with excited gestures.",
  "footsteps, laughter", "slow lateral dolly following him.")
k(28, "Dikkat çekmemek için İngilizce isim",
  f"{FUAD} smiles and whispers an idea; the friends lean in and grin, nodding.",
  "whisper, warm music", "slow push-in to the huddle.")
k(30, "Siyah çoraplar",
  "Close-up by lamplight: hands pull long black stockings out of a wrapped parcel and hold them up proudly; the friends laugh quietly.",
  "fabric rustle, soft laughter", "macro close-up, slow tilt up to their faces.")
# Gizli Hazırlık
k(31, "Top, ayakkabı, forma gizlice tedarik ediliyor",
  f"A dim back street: a merchant secretly hands {FUAD} a wrapped parcel containing {TOP} and boots from under his counter, glancing around.",
  "rustle, distant footsteps", "over-the-shoulder shot, rack focus to the parcel.")
k(32, "Gözlerden uzak antrenman",
  f"Early misty morning in a hidden garden behind high walls: {TAKIM} practice passing {TOP} quietly.",
  "soft kicks, birds", "slow Steadicam glide among the trees toward the players.")
k(33, "Yakalanmamak için kaçıyorlar",
  f"A whistle sounds in the distance; {TAKIM} grab their ball and coats and run off into the trees, laughing nervously.",
  "distant whistle, running feet", "fast tracking shot running behind them.")
k(34, "Ailelerine bile söylemiyorlar",
  f"At home, {FUAD} sneaks out of the front door at dawn with a bag on his shoulder while his mother sleeps in the next room.",
  "creaking floor, soft music", "slow push-in from inside the room to the door.")
k(35, "Her antrenman büyük güne yaklaştırıyor",
  f"Time-lapse in one shot: the hidden garden through sunrise, noon and dusk as {TAKIM} train harder, passing and shooting.",
  "time whoosh, rising music", "locked-off wide time-lapse.")
k(36, "Gerçek maça hazırlar",
  f"Evening: {TAKIM} stand in a line in the hidden garden in their white shirts and black stockings, proud and ready.",
  "heroic music, wind", "slow lateral dolly along their determined faces.")
# İlk Maç
k(37, "Kadıköy'de Rum takımı Elpis ile maç",
  f"An open meadow in Kadıköy: {TAKIM} walk onto the field toward a team of young Greek players in blue-and-white kits; they shake hands.",
  "crowd murmurs, birds", "slow crane rising over the two teams.")
k(39, "Sahaya çıkış: heyecan",
  f"Close-up of {FUAD} in his football kit taking a deep breath, hand on his chest, as the team walks onto the grass.",
  "heartbeat, crowd", "slow-motion low-angle tracking shot.")
k(40, "Kenarda meraklı kalabalık",
  "Curious spectators in fezzes, hats and headscarves gather along the edge of the meadow, children climbing a tree to see.",
  "murmurs, children laughing", "slow lateral dolly along the crowd.")
k(41, "Düdük çalıyor: ilk maç başlıyor",
  f"A referee in a dark coat blows a whistle; {TOP} is kicked off in the center of the meadow.",
  "whistle, cheers", "ground-level slow-motion shot of the kick-off, crane up.")
k(42, "Rakipler çok tecrübeli",
  f"The Greek team passes the ball skillfully around the struggling {TAKIM}.",
  "kicks, crowd cheering", "Steadicam following the ball through the players.")
k(43, "İlk kez gerçek bir rakiple",
  f"A young player in black stockings slips on the grass while chasing the ball, then gets up again with determination.",
  "thud, crowd 'oh'", "low-angle tracking shot.")
k(45, "Asıl sürpriz maçtan sonra",
  f"After the match, {TAKIM} sit tired on the grass at dusk, laughing despite the defeat; a dark carriage stops at the edge of the field.",
  "evening wind, carriage wheels, ominous drone", "slow push-in toward the carriage.")
# Baskın
k(46, "Haber yetkililere ulaşıyor",
  f"In a dim office, an official reads a report and slams it on the desk, then gestures sharply to policemen in Ottoman uniforms.",
  "paper slam, tense drums", "slow push-in on the official.")
k(47, "Polisler sahaya geliyor",
  "Dusk: Ottoman policemen in dark uniforms and fezzes with lanterns march across the misty meadow toward the players.",
  "marching boots, whistles", "low-angle shot from the grass as they approach.")
k(48, "Gençler dört bir yana kaçıyor",
  f"{TAKIM} scatter in all directions across the misty meadow, jumping over a low wall; lantern beams swing behind them.",
  "running, whistles, shouts without words", "fast handheld-style tracking shot following one runner.")
k(49, "Fuad Hüsnü yakalanıyor ve sorguya götürülüyor",
  f"Two policemen take {FUAD} by the arms and lead him away calmly toward the dark carriage; he looks back at the field (no violence).",
  "footsteps, carriage door", "slow push-in on his face.")
k(50, "Futbol oynamak o dönemde riskliydi",
  f"In a candle-lit interrogation room, {FUAD} sits upright across a desk from a stern officer who points at a football on the table.",
  "clock ticking, silence", "slow lateral dolly around the table.")
k(51, "Siyah Çoraplılar dağılıyor",
  "Night: a pair of long black stockings lies abandoned on the wet grass of the empty misty meadow, a lantern going out nearby.",
  "wind, sad music", "slow crane up from the stockings to the empty field.")
k(52, "İmkânsızı başarmışlardı",
  f"Dawn: {FUAD} walks out of a stone building, the first sunlight on his face, and smiles slightly.",
  "birds, hopeful music", "slow pull-back from his face.")
k(53, "İlk kez bir Türk takımı maça çıkmıştı",
  f"A dreamlike memory shot: {TAKIM} walking onto the field in slow motion in golden light, as if remembered.",
  "emotional music swell", "slow-motion tracking shot.")
# Saklı İsimler
k(54, "Yasaklar futbol sevgisini bitirmiyor",
  "Children in a narrow cobbled alley kick a ball made of rags between wooden houses, laughing.",
  "kicks, laughter", "low tracking shot following the rag ball.")
k(55, "Takma isimlerle yabancı takımlarda",
  f"A young Turkish man takes off his fez in a changing room, puts on a foreign club's shirt and a cap, glancing in the mirror.",
  "fabric rustle, tense music", "slow push-in through the mirror.")
k(56, "Sahada İngiliz gibi görünüyorlar",
  f"On the field, the disguised young man plays among {INGILIZ}, scoring a goal; teammates cheer, unaware of who he is.",
  "kick, cheer", "slow-motion tracking shot.")
k(57, "Gizli tutku",
  "Night: young men gather in a back room around a table covered with a hand-drawn football pitch, moving coins as players by lamplight.",
  "whispers, clinking coins", "slow orbit around the table.")
k(58, "Bir okulun koridorları",
  "A long arched corridor of a grand old school building with tall windows; morning light falls across the stone floor; students walk past.",
  "footsteps, school bell", "slow Steadicam glide down the corridor.", yer="A grand Ottoman lycée in Istanbul in 1905.")
# Okuldaki Devrim
k(59, "1905: Galatasaray Mekteb-i Sultanisi",
  "The grand gate and courtyard of a historic Ottoman lycée in Istanbul with tall plane trees; students in dark jackets and fezzes cross the yard.",
  "birds, distant bell", "majestic crane descending through the trees to the gate.", yer="Galata, Istanbul, in 1905.")
k(60, "Ali Sami arkadaşlarını topluyor",
  f"{OGRENCI}: the leader calls his classmates together in the courtyard, gesturing excitedly.",
  "chatter, birds", "slow push-in on the leader.", yer="An Ottoman lycée courtyard in Istanbul, 1905.")
k(61, "Ders arasında takım kurma kararı",
  f"In a classroom with wooden desks and a blackboard during a break, {OGRENCI} gather around the leader's desk and put their hands together in the middle.",
  "chairs scraping, excited whispers", "top-down crane down to the stacked hands.", yer="An Ottoman lycée classroom, 1905.")
k(62, "İsim için uzun tartışma",
  f"{OGRENCI} argue playfully around a desk, scribbling and crossing out names on paper (unreadable).",
  "laughter, chatter", "slow lateral dolly.", yer="An Ottoman lycée classroom, 1905.")
k(63, "Okulun adı: Galatasaray",
  f"The leader looks out the classroom window at the school's grand gate, smiles with an idea and turns to his friends, who cheer.",
  "cheers, warm music", "over-the-shoulder shot toward the gate, then reverse to the cheering friends.", yer="An Ottoman lycée in Istanbul, 1905.")
k(64, "Bu takım dağılmadı",
  f"{OGRENCI} in simple football kits play happily on a small field, passing {TOP}.",
  "kicks, laughter", "Steadicam following the ball.", yer="Istanbul, 1905-1906.")
k(65, "Bugüne kadar süren kulüp",
  "Time-lapse in one shot: the same small schoolyard field through seasons and years, the trees growing, generations of students playing.",
  "time whoosh, warm music", "locked-off wide time-lapse.", yer="Istanbul, 1905 onward.")
k(66, "Başta temkinli: sessiz maçlar",
  f"{OGRENCI} play quietly on a field at dusk, glancing at the road where a policeman passes; they freeze, then continue when he leaves.",
  "soft kicks, footsteps, tense pause", "wide static shot, then slow push-in.", yer="Istanbul, 1906.")
# Özgürlük Rüzgârı
k(67, "1908: her şeyi değiştiren gelişme",
  "Morning: crowds pour into the streets of Istanbul waving hats and fezzes, newspapers flying (no readable text), joy on every face.",
  "cheering crowd, bells", "high crane over the celebrating crowd.", yer="Istanbul in July 1908.")
k(69, "Basın, toplanma ve dernek kurma özgürlüğü",
  "A print shop runs at full speed, workers stacking fresh newspapers; outside, people read them aloud to each other (no readable text).",
  "printing press, chatter", "slow lateral dolly from the press to the street.", yer="Istanbul in 1908.")
k(70, "Futbol gölgelerden güneşe",
  f"The misty meadow in Kadıköy transforms in one shot: fog lifts and golden sunlight floods the field as young Turkish players run out with {TOP}.",
  "rising orchestral music, cheers", "slow crane rising as the fog clears.")
k(71, "Yeni kulüpler birbiri ardına",
  "Several groups of young men in different colored football shirts (no crests) jog onto different fields along the coast, each with a ball.",
  "cheers, kicks", "aerial tracking shot along the shore.", yer="Istanbul's Asian and European shores, 1908-1910.")
k(73, "Jimnastik kulübünden futbola",
  "In an outdoor gymnasium yard, young men exercising on parallel bars stop as one rolls a football toward them; they grin and start kicking it.",
  "gym sounds, laughter, kicks", "slow push-in.", yer="Istanbul, around 1910.")
k(74, "Çayırlar Türk gençlerinin sesiyle dolu",
  "A sunny meadow by the sea in Kadıköy full of young Turkish players in many small games, spectators with fezzes cheering, kites in the sky.",
  "joyful crowd, kicks, gulls", "high crane over the busy meadow.")
# İlk Zafer
k(75, "İngilizlerin kurduğu lig",
  f"A formal league match: {INGILIZ} line up on a well-marked field; English officials in bowler hats stand by a small table with a silver cup.",
  "brass band, applause", "slow lateral dolly along the line-up.", yer="Istanbul around 1906.")
k(76, "Yıllarca yabancı takımlar şampiyon",
  "English players lift a silver cup and pose for a photograph while the crowd applauds politely.",
  "applause, camera shutter", "slow push-in.", yer="Istanbul around 1906.")
k(78, "Galatasaray ilk Türk şampiyon",
  "Young Turkish players in simple kits (no crest) celebrate wildly on the field, lifting a shining silver cup toward the golden sky while the crowd throws fezzes in the air.",
  "roaring crowd, triumphant music", "low-angle slow-motion crane rising up to the raised cup with sun flare.", yer="Istanbul in 1909.")
k(79, "Kenardan izleyen çocuklar artık kupayı kaldırıyor",
  f"Match cut in one shot: the young {FUAD}'s longing face behind the fence fades into the joyful faces of the champions lifting the cup in golden light.",
  "emotional music swell", "slow push-in from the fence to the celebration.")
# Bugün
k(81, "Bugün: dolu stadyum",
  "Present day: a huge modern stadium packed with cheering fans under floodlights at night, confetti and smoke in the air (no logos, no flags).",
  "roaring crowd, chants without words", "majestic aerial drone shot descending into the stadium.", yer="A modern stadium in Turkey today.")
k(82, "Sokaklarda, okul bahçelerinde, köy meydanlarında çocuklar",
  "Present day: children play football in a narrow street, a schoolyard and a village square in golden evening light, laughing.",
  "children laughing, kicks", "slow lateral tracking shot along the street game.", yer="Turkey today.")
k(83, "Final: Kadıköy çayırı, siyah çoraplı gençlerin hayali",
  f"Golden dusk on the old Kadıköy meadow by the sea: the faint glowing silhouettes of {TAKIM} with their black stockings run across the grass and fade into the light as a modern child kicks a ball through them.",
  "emotional orchestral finale, sea breeze", "slow majestic crane rising over the meadow and the Bosphorus.")

CIZIM = {7: "kart: İzmir 1890'lar", 29: "kart: BLACK STOCKINGS = SİYAH ÇORAPLILAR", 38: "kart: 1899 / 1901",
         44: "kart: 5-0", 68: "kart: 1908 · II. Meşrutiyet", 72: "kart: 1907 Fenerbahçe", 77: "kart: 1908-1909",
         80: "kart: 120+ yıl"}

if __name__ == "__main__":
    out = ["# İlk Türk Futbol Takımı — Veo prompt'ları (gotik dönem sineması)\n",
           "Her klip **ayrı yeni video**, **16:9 yatay**. Dosyaları numarasıyla yükle (`FT01.mp4`, `FT02.mp4`…).",
           f"Cümle {', '.join(map(str, CIZIM))} için klip gerekmiyor; kartları ben çiziyorum. "
           "Klipler 3 parti halinde üretilebilir: **1. parti FT01–FT27**, **2. parti FT28–FT54**, **3. parti FT55–son**.\n"]
    for n, (c, oz, p) in enumerate(B, 1):
        if n in (1, 28, 55):
            out.append(f"\n# ===== {(n - 1) // 27 + 1}. PARTİ =====\n")
        out.append(f"## FT{n:02d} · {'kanca' if c == 0 else 'cümle ' + str(c)} — {oz}\n```\n{p}\n```\n")
    open("promptlar.md", "w").write("\n".join(out))
    eksik = [i for i in range(1, 84) if i not in {c for c, _, _ in B} | set(CIZIM)]
    print(len(B), "klip, eksik:", eksik)
