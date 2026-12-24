# English and Filipino text for the landing pages built by build_seo.py (/en/..., /fil/...)
def ol(*items): return "<ol>" + "".join(f"<li><b>{a}</b> {b}</li>" for a,b in items) + "</ol>"
def pp(x): return f"<p>{x}</p>"
UI = {
 "th": dict(eb="หาเพื่อนเล่นเกม", post="ตั้งประกาศหาตี้", live="ห้องที่เปิดอยู่ตอนนี้", load="กำลังโหลด…", faq="คำถามที่พบบ่อย", app="ดาวน์โหลดแอป", priv="นโยบายความเป็นส่วนตัว", foot="เว็บหาเพื่อนเล่นเกมสำหรับคนไทย", main="หน้าหลัก",
   none="ตอนนี้ยังไม่มีห้องว่าง สร้างห้องแรกแล้วรอเพื่อนเข้ามา หรือตั้งประกาศหาตี้ล่วงหน้าไว้ก่อนก็ได้", err="ดูห้องทั้งหมดได้ในเว็บ", ppl="คน"),
 "en": dict(eb="Find gaming friends", post="Post a party", live="Rooms open right now", load="Loading…", faq="Common questions", app="Get the app", priv="Privacy", foot="Find friends to play with", main="Main",
   none="No open rooms right now. Make the first one, or post a party for later and get notified when someone asks to join.", err="See all rooms on the site.", ppl="players"),
 "fil": dict(eb="Maghanap ng kalaro", post="Mag-post ng party", live="Mga bukas na room ngayon", load="Naglo-load…", faq="Mga madalas itanong", app="Kunin ang app", priv="Privacy", foot="Hanap ng kalaro sa paborito mong game", main="Pangunahin",
   none="Wala pang bukas na room ngayon. Gumawa ng una, o mag-post ng party para mamaya at ma-notify kapag may gustong sumali.", err="Tingnan ang lahat ng room sa site.", ppl="players"),
}
NAMES = dict(valorant="Valorant", cs2="CS2", lol="LoL", dota2="Dota 2", pubg="PUBG", apex="Apex", rov="RoV", mlbb="MLBB", roblox="Roblox")
# slug: full name, team size, roles, modes, ranks, then what is specific to the game in English and Filipino
G = {
 "mlbb": ("Mobile Legends: Bang Bang", 5, "EXP Lane, Gold Lane, Mid Lane, Jungle and Roam", "Ranked, Classic, Brawl, event modes or a Custom room for scrims",
   "Warrior, Elite, Master, Grandmaster, Epic, Legend, Mythic, Mythical Honor, Mythical Glory and Mythical Immortal",
   ("Settle the lanes before the draft", "Most bad solo queue games start in the draft: two people want Gold Lane and nobody wants to Roam. A room on GameZone lists the lanes that are still open, so whoever joins already knows which one is theirs. A full five that agreed on lanes can plan the draft instead of arguing about it."),
   ("Ayusin ang lane bago mag-draft", "Madalas sa draft pa lang talo na: dalawa ang gustong mag-Gold Lane at walang gustong mag-Roam. Sa GameZone, nakalagay sa room kung anong lane pa ang bakante, kaya alam agad ng sasali kung ano ang lalaruin niya. Kapag lima na kayong nagkasundo sa lane, plano na ng draft ang pag-uusapan, hindi agawan.")),
 "valorant": ("Valorant", 5, "Duelist, Controller, Initiator and Sentinel", "Competitive, Unrated, Swiftplay, Premier, Spike Rush, Deathmatch or Custom",
   "Iron, Bronze, Silver, Gold, Platinum, Diamond, Ascendant, Immortal and Radiant",
   ("Build a team, not five Duelists", "Ranked is easier with someone on smokes and someone who trades you. Room hosts mark the roles they still need, and every profile shows role, rank and whether the player uses a mic. Competitive also limits how far apart ranks can be in one party, so set the rank range on your room before inviting people."),
   ("Team ang buuin, hindi limang Duelist", "Mas madali ang ranked kapag may nag-i-smoke at may sasalo sa iyo. Minamarkahan ng host kung anong role pa ang kulang, at makikita sa profile ang role, rank, at kung may mic ang player. May limit din ang Competitive sa agwat ng rank sa isang party, kaya itakda muna ang rank range ng room.")),
 "cs2": ("Counter-Strike 2", 5, "Entry Fragger, AWPer, Support, Lurker and IGL", "Premier, Competitive, Wingman, Deathmatch or a FACEIT / Custom room",
   "Silver, Gold Nova, Master Guardian, Distinguished Master Guardian, Legendary Eagle, Legendary Eagle Master, Supreme and Global Elite",
   ("A Premier stack that talks", "Premier rewards teams that share utility and make calls. Decide who takes the AWP and who leads before the first round. If you play Premier, write your CS Rating in the room title so people can see whether the match suits them. Only two of you? Pick Wingman."),
   ("Premier stack na nag-uusap", "Malaki ang lamang ng team na nagtutulungan sa utility at may tumatawag. Pag-usapan muna kung sino ang AWP at sino ang IGL. Kung Premier ang laro, ilagay ang CS Rating sa pangalan ng room. Dalawa lang kayo? Wingman ang piliin.")),
 "lol": ("League of Legends", 5, "Top, Jungle, Mid, ADC and Support", "Ranked Solo/Duo, Ranked Flex, Normal Draft, ARAM, Arena or Clash",
   "Iron, Bronze, Silver, Gold, Platinum, Emerald, Diamond, Master, Grandmaster and Challenger",
   ("Duo for Solo/Duo, five for Flex and Clash", "Pick the room size by queue: two for Solo/Duo, a full five for Clash, and whatever you like for ARAM. Say which role you are leaving open, for example a Support for your ADC, and players can take that spot when they join."),
   ("Duo para sa Solo/Duo, lima para sa Flex at Clash", "Piliin ang laki ng room ayon sa queue: dalawa sa Solo/Duo, buong lima sa Clash, at kahit ilan sa ARAM. Sabihin kung anong role ang bakante, halimbawa Support para sa ADC mo, para iyon ang kunin ng sasali.")),
 "dota2": ("Dota 2", 5, "Carry (Pos 1), Mid (Pos 2), Offlane (Pos 3), Soft Support (Pos 4) and Hard Support (Pos 5)", "Ranked All Pick, Unranked All Pick, Turbo, Ability Draft or a Custom Lobby",
   "Herald, Guardian, Crusader, Archon, Legend, Ancient, Divine and Immortal",
   ("Fill positions 1 to 5 first", "A stack without a Hard Support is a long evening. Rooms show which positions are still missing, so supports are wanted from the moment they open the page. Short on time? Make it a Turbo room."),
   ("Punuin muna ang Pos 1 hanggang 5", "Mahaba ang gabi kapag walang Hard Support ang stack. Nakikita sa room kung anong position pa ang kulang, kaya alam agad ng support na kailangan siya. Kulang sa oras? Gawing Turbo ang room.")),
 "pubg": ("PUBG", 4, "Fragger, Support, Sniper, Scout and IGL", "Ranked Classic, Classic, Arena / TDM, event modes or a Custom / Scrim room",
   "Bronze, Silver, Gold, Platinum, Diamond, Crown, Ace, Ace Master, Ace Dominator and Conqueror",
   ("One squad, one drop", "Squads fall apart when everyone lands somewhere else. Talk in the room's voice chat before the plane leaves, agree on a drop and on who calls rotations. Rooms hold up to four, and you can set one up for just a duo."),
   ("Isang squad, isang drop", "Nasisira ang squad kapag kani-kaniyang baba. Mag-usap muna sa voice chat ng room bago lumipad ang eroplano, pagkasunduan ang drop at kung sino ang tatawag ng rotation. Hanggang apat ang room, puwede ring duo lang.")),
 "apex": ("Apex Legends", 3, "Assault, Skirmisher, Recon, Support and Controller", "Ranked (Trios), Trios, Duos, Mixtape or a Private Match",
   "Rookie, Bronze, Silver, Gold, Platinum, Diamond, Master and Apex Predator",
   ("Three players, so each one counts", "With only three on a team, one random who leaves early costs you the match. Look for two teammates whose Legend classes work with yours, and check how seriously they play before you queue for Ranked."),
   ("Tatlo lang kayo, kaya mahalaga ang bawat isa", "Kapag tatlo lang ang team, isang random na umalis ay talo na. Maghanap ng dalawang kakampi na bagay ang Legend class sa iyo, at tingnan kung gaano sila kaseryoso bago mag-Ranked.")),
 "rov": ("RoV (Arena of Valor)", 5, "Dark Slayer Lane, Abyssal Dragon Lane, Mid Lane, Jungle and Roam / Support", "Ranked Match, Normal Match or the other in-game modes",
   "Bronze, Silver, Gold, Platinum, Diamond, Commander and Conqueror",
   ("Playing on the Thai server", "RoV is the Thai release of Arena of Valor. Accounts on different regional servers may not be able to play together, so check the country shown on a room and ask the host which server they use before you join."),
   ("Kung sa Thai server ka naglalaro", "RoV ang tawag sa Arena of Valor sa Thailand. Maaaring hindi makapaglaro nang magkasama ang mga account na magkaiba ang server, kaya tingnan ang bansang nakalagay sa room at tanungin ang host kung anong server siya.")),
 "roblox": ("Roblox", 0, "", "", "",
   ("Rooms are made for one map", "Put the link to a Roblox experience in your room and the site fills in its name, so everyone who joins opens the same map. Blox Fruits, Doors, Brookhaven, Grow a Garden or any other one works."),
   ("Isang map ang bawat room", "Ilagay ang link ng Roblox experience sa room at kusang lalabas ang pangalan nito, kaya iisang map ang bubuksan ng lahat. Puwede ang Blox Fruits, Doors, Brookhaven, Grow a Garden, o kahit ano pa.")),
}
def game(lang, slug):
    full,n,roles,modes,ranks,en,fil = G[slug]; nm = NAMES[slug]; short = nm if slug!="rov" else "RoV"
    rf = lambda x: x.replace(" and "," at ").replace(" or "," o ")
    if lang=="en":
        if slug=="roblox":
            return dict(title="Find Roblox Friends to Play With, Map by Map | GameZone", desc="Find people to play Roblox with. Open a room for Blox Fruits, Doors or any map, share the link and talk in voice chat. Free, ages 13 and up.",
              h1="Find friends to play Roblox", lead="Meet people who want the same map as you, share the link and jump in together with voice chat.", cta="Open Roblox rooms",
              body=[("How it works", ol(("Sign up free","and add your Roblox username so people can add you."),("Pick a map","or paste its link."),("Join a room or make one","and say how you play: farming, finishing levels or just hanging out."),("Talk in the room","while you play."))),
                    (en[0],pp(en[1])),("Younger players","<p>GameZone is for ages 13 and up. Players under 18 and adults are kept apart, and you can report or block anyone. Never share your password.</p>")],
              faq=[("Is it free?","Yes. Signing up, rooms and voice chat are all free."),("How old do I have to be?","13 or older."),("Can I play with people from my country?","Yes. Rooms show the host's country and you can filter by it.")])
        return dict(title=f"Find {short} Teammates by Rank and Role | GameZone", desc=f"Find friends to play {full} with. Filter rooms by rank, role and country, talk in built-in voice chat and queue together. Free.",
          h1=f"Find {nm} teammates", lead=f"Find {full} players near your rank who fill the roles you are missing, and talk in the browser before you queue.", cta=f"Open {nm} rooms",
          body=[("How to find a team", ol(("Sign up free",f"and add your in-game name, rank and role: {roles}."),("Choose a mode.",f"{modes}."),("Join a room or make one.","Set the rank range, the roles you need and the kind of player you want."),("Talk, then queue.","Every room has voice chat, with no extra app to install."))),
                (en[0],pp(en[1])),
                (f"{nm} ranks on GameZone",pp(f"You can set a room's rank range using {ranks}. The site checks a player's profile rank before letting them in.")),
                ("Nobody online right now?","<p>Post a party for later with the time, rank and roles you want. Players ask to join, you choose who gets in, and the room opens 15 minutes before you start.</p>")],
          faq=[("Is GameZone free?","Yes. Signing up, rooms and voice chat are all free."),(f"How many people can be in a {nm} room?",f"Up to {n}, or fewer if you want a smaller group."),("Can I find players from my country?","Yes. Rooms and party posts show the host's country and you can filter by it."),("Do I need Discord?","No. Voice chat runs in your browser on phone or computer.")])
    if slug=="roblox":
        return dict(title="Hanap Kalaro sa Roblox, Pumili ng Map | GameZone", desc="Maghanap ng kalaro sa Roblox. Gumawa ng room para sa Blox Fruits, Doors o kahit anong map, i-share ang link at mag-voice chat. Libre, edad 13 pataas.",
          h1="Maghanap ng kalaro sa Roblox", lead="Hanapin ang mga gustong maglaro ng parehong map, i-share ang link, at sabay-sabay pumasok nang may voice chat.", cta="Buksan ang Roblox rooms",
          body=[("Paano gamitin", ol(("Mag-sign up nang libre","at ilagay ang Roblox username mo para ma-add ka nila."),("Pumili ng map","o i-paste ang link nito."),("Sumali o gumawa ng room","at sabihin kung farming, pagtapos ng levels, o tambay lang."),("Mag-usap sa room","habang naglalaro."))),
                (fil[0],pp(fil[1])),("Para sa mas batang players","<p>Edad 13 pataas ang GameZone. Magkahiwalay ang mga wala pang 18 at ang mga adult, at puwede kang mag-report o mag-block. Huwag ibigay ang password mo kahit kanino.</p>")],
          faq=[("Libre ba?","Oo. Libre ang sign up, mga room, at voice chat."),("Ilang taon dapat?","13 pataas."),("Puwede bang maghanap ng taga-Pilipinas?","Oo. Nakalagay sa room ang bansa ng host at puwede mo itong i-filter.")])
    return dict(title=f"Hanap Kakampi sa {short} ayon sa Rank at Role | GameZone", desc=f"Maghanap ng kalaro sa {full}. I-filter ang room ayon sa rank, role, at bansa, mag-voice chat sa browser, at sabay mag-queue. Libre.",
      h1=f"Maghanap ng kakampi sa {nm}", lead=f"Hanapin ang mga {full} player na malapit sa rank mo at pupuno sa kulang na role, at mag-usap sa browser bago mag-queue.", cta=f"Buksan ang {nm} rooms",
      body=[("Paano humanap ng team", ol(("Mag-sign up nang libre",f"at ilagay ang in-game name, rank, at role mo: {rf(roles)}."),("Pumili ng mode.",f"{rf(modes)}."),("Sumali o gumawa ng room.","Itakda ang rank range, kulang na role, at klase ng player na gusto mo."),("Mag-usap, saka mag-queue.","May voice chat ang bawat room, walang kailangang i-install."))),
            (fil[0],pp(fil[1])),
            (f"Mga rank ng {nm} sa GameZone",pp(f"Puwede mong itakda ang rank range ng room gamit ang {rf(ranks)}. Tinitingnan ng site ang rank sa profile bago papasukin ang player.")),
            ("Walang online ngayon?","<p>Mag-post ng party para mamaya: oras, rank, at role na kailangan. Hihiling silang sumali, ikaw ang pipili, at magbubukas ang room 15 minuto bago magsimula.</p>")],
      faq=[("Libre ba ang GameZone?","Oo. Libre ang sign up, mga room, at voice chat."),(f"Ilan ang puwede sa isang {nm} room?",f"Hanggang {n}, o mas kaunti kung gusto mo."),("Puwede bang maghanap ng taga-Pilipinas?","Oo. Nakalagay sa room at party post ang bansa ng host at puwede mo itong i-filter."),("Kailangan ba ng Discord?","Hindi. Sa browser mismo ang voice chat, sa phone man o computer.")])
ALL = "Valorant, CS2, Mobile Legends, LoL, Dota 2, PUBG, Apex Legends, RoV and Roblox"
OTHER = {
 "en": {
  "": dict(title="GameZone: Find Friends to Play Games With", desc=f"Find teammates for {ALL}. Match by rank, role, play style and country, with built-in voice chat. Free.",
    h1="Find friends to play with", lead="Pick your game, find people near your rank who play the way you do, and talk in the browser before you start.", cta="Open GameZone",
    body=[("Three ways to find a team", ol(("Join a room","that is open now, or make your own and set the rank, role and age you want."),("Post a party","for tonight or the next few days and approve who joins."),("Use quick match","to chat with one player who wants the same game. You don't need an account."))),
          ("Know who you are playing with","<p>Profiles show rank, roles, play times, country and play style. Players under 18 are kept apart from adults, and you can block or report anyone.</p>")],
    faq=[("Is GameZone free?","Yes. Rooms, party posts, quick match and voice chat are free."),("Which games are supported?",ALL+"."),("Which languages does the site have?","English, Filipino, Thai, Chinese and Japanese."),("How old do I have to be?","13 or older.")]),
  "party": dict(title="Plan a Gaming Party for Tonight | GameZone", desc="Post when you want to play, the rank and roles you need, and let players ask to join. Get notified, choose your team and meet in a voice room.",
    h1="Plan a party for later", lead="You don't have to be online at the same time. Say when you want to play and get notified when someone asks to join.", cta="See party posts",
    body=[("How party posts work", ol(("Post it.","Choose the game, a time within the next 3 days, party size, rank and roles."),("Choose who joins.","You get a notification for each request."),("Meet in the room.","It opens 15 minutes before the start, with voice chat."))),
          ("Who it helps","<p>People who work or study all day and only play at night, and anyone building a regular group. Post in the morning and see who has asked by the evening.</p>")],
    faq=[("How far ahead can I post?","Up to 3 days, and at least 10 minutes from now."),("How many posts can I have?","Three at a time."),("Is it free?","Yes.")]),
  "quick-match": dict(title="Quick Match: Find Someone to Play With, No Account | GameZone", desc="Pick a game, mode and rank, get matched with a player who wants the same, and chat anonymously before you play. No sign up needed.",
    h1="Quick match", lead="Choose a game, mode and rank. We match you with someone who wants the same thing, and you can start without an account.", cta="Start a quick match",
    body=[("How it works", ol(("Choose","the game, mode, play style and your rank."),("Get matched","with someone close to your rank."),("Chat","without showing who you are. Swap in-game names if you get along, or move on to the next person."))),
          ("Staying safe","<p>Players under 18 are not matched with adults. Your name stays hidden until you decide to show it, and every chat has a report button.</p>")],
    faq=[("Do I need an account?","No. An account adds voice rooms and a friends list."),("Which games can I use it for?",ALL+".")]),
 },
 "fil": {
  "": dict(title="GameZone: Maghanap ng Kalaro sa Paborito Mong Game", desc="Maghanap ng kakampi sa Mobile Legends, Valorant, CS2, LoL, Dota 2, PUBG, Apex, RoV at Roblox ayon sa rank, role, at bansa. May voice chat. Libre.",
    h1="Maghanap ng kalaro", lead="Piliin ang game mo, hanapin ang mga malapit sa rank mo at kapareho mong maglaro, at mag-usap sa browser bago magsimula.", cta="Buksan ang GameZone",
    body=[("Tatlong paraan para makahanap ng team", ol(("Sumali sa room","na bukas ngayon, o gumawa ng sarili at itakda ang rank, role, at edad."),("Mag-post ng party","para mamayang gabi o sa susunod na mga araw, at ikaw ang pipili kung sino ang sasali."),("Mag-quick match","para maka-chat ang isang player na parehong game ang gusto. Hindi kailangan ng account."))),
          ("Kilalanin muna ang kalaro mo","<p>Makikita sa profile ang rank, role, oras ng laro, bansa, at istilo ng paglalaro. Magkahiwalay ang mga wala pang 18 at ang mga adult, at puwede kang mag-block o mag-report.</p>")],
    faq=[("Libre ba ang GameZone?","Oo. Libre ang mga room, party post, quick match, at voice chat."),("Anong mga game ang mayroon?","Mobile Legends, Valorant, CS2, LoL, Dota 2, PUBG, Apex Legends, RoV, at Roblox."),("May Filipino ba ang site?","Oo. Mayroon ding English, Thai, Chinese, at Japanese."),("Ilang taon dapat?","13 pataas.")]),
  "party": dict(title="Mag-plano ng Party para Mamayang Gabi | GameZone", desc="I-post kung kailan ka maglalaro at anong rank at role ang kailangan. Ma-notify kapag may gustong sumali, piliin ang team, at magkita sa voice room.",
    h1="Mag-plano ng party para mamaya", lead="Hindi kailangang sabay kayong online. Sabihin kung kailan ka maglalaro at ma-notify kapag may gustong sumali.", cta="Tingnan ang mga party post",
    body=[("Paano ang party post", ol(("I-post.","Piliin ang game, oras sa loob ng 3 araw, dami ng tao, rank, at role."),("Pumili ng sasali.","May notification sa bawat request."),("Magkita sa room.","Magbubukas ito 15 minuto bago magsimula, may voice chat."))),
          ("Para kanino ito","<p>Para sa mga may trabaho o klase buong araw at gabi lang nakakapaglaro, at sa mga gustong bumuo ng regular na grupo. Mag-post sa umaga at tingnan sa gabi kung sino ang humiling.</p>")],
    faq=[("Gaano kaaga puwedeng mag-post?","Hanggang 3 araw, at hindi bababa sa 10 minuto mula ngayon."),("Ilang post ang puwede?","Tatlo nang sabay."),("Libre ba?","Oo.")]),
  "quick-match": dict(title="Quick Match: Hanap Kalaro Agad, Walang Account | GameZone", desc="Pumili ng game, mode, at rank, ma-match sa player na pareho ang gusto, at mag-chat nang anonymous bago maglaro. Hindi kailangang mag-sign up.",
    h1="Quick match", lead="Pumili ng game, mode, at rank. Ima-match ka namin sa kapareho mo ng gusto, at puwedeng magsimula kahit walang account.", cta="Magsimula ng quick match",
    body=[("Paano gamitin", ol(("Piliin","ang game, mode, istilo ng laro, at rank mo."),("Ma-match","sa player na malapit sa rank mo."),("Mag-chat","nang hindi ipinapakita kung sino ka. Magpalitan ng in-game name kung magkasundo, o lumipat sa iba."))),
          ("Para ligtas","<p>Hindi ima-match ang mga wala pang 18 sa mga adult. Nakatago ang pangalan mo hangga't hindi mo ipinapakita, at may report button ang bawat chat.</p>")],
    faq=[("Kailangan ba ng account?","Hindi. Kapag may account, may voice room at friends list ka."),("Anong mga game ang puwede?","Mobile Legends, Valorant, CS2, LoL, Dota 2, PUBG, Apex Legends, RoV, at Roblox.")]),
 },
}
APP = {"":"#home","party":"#parties","quick-match":"#quick"}
ORDER = {"en":["valorant","cs2","mlbb","lol","dota2","pubg","apex","roblox","rov"], "fil":["mlbb","valorant","dota2","lol","cs2","pubg","roblox","apex","rov"]}
EXTRA = {"en":{"party":"Plan a party","quick-match":"Quick match"}, "fil":{"party":"Party para mamaya","quick-match":"Quick match"}}
def pages(lang):
    out = []
    for s in [""]+ORDER[lang]+["party","quick-match"]:
        d = dict(OTHER[lang][s]) if s in OTHER[lang] else game(lang,s)
        d.update(slug=s, lang=lang, game=s if s in G else None, app=APP.get(s,"#"+s)); out.append(d)
    return out
def nav(lang): return [(s,NAMES[s]) for s in ORDER[lang]] + list(EXTRA[lang].items())
