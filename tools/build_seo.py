# Builds the static, Google-readable landing pages (/valorant/, /rov/, ...) from the data below.
# Run: python3 tools/build_seo.py   (writes <slug>/index.html, seo.css and sitemap.xml)
import json, os, sys, datetime, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_intl as I
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://joingamezone.com"
SB_URL = "https://eqmwmzdpqhtsstnusqub.supabase.co"
SB_KEY = "sb_publishable_m-OUc5846sp8OiHqmytqyQ_KPpkd5cx"  # public key, same one the site ships
TODAY = datetime.date.today().isoformat()
NAV = [("valorant","หาเพื่อนเล่น Valorant"),("cs2","หาเพื่อนเล่น CS2"),("lol","หาเพื่อนเล่น LoL"),("dota2","หาเพื่อนเล่น Dota 2"),("pubg","หาเพื่อนเล่น PUBG"),("apex","หาเพื่อนเล่น Apex"),("rov","หาเพื่อนเล่น RoV"),("mlbb","หาเพื่อนเล่น MLBB"),("roblox","หาเพื่อนเล่น Roblox"),("party","หาตี้ล่วงหน้า"),("quick-match","จับคู่ด่วน"),("tournament","ทัวร์นาเมนต์"),("hire","จ้างเพื่อนเล่นเกม"),("streamer","สำหรับสตรีมเมอร์")]

PAGES = [
 dict(slug="valorant", game="valorant", app="#valorant",
  title="หาเพื่อนเล่น Valorant หาตี้วาโล ไต่แรงค์ คอลไทย | GameZone",
  desc="หาเพื่อนเล่น Valorant หาตี้วาโลตามแรงค์ ตำแหน่ง และนิสัย เปิดห้องหาตี้ Competitive, Unrated, Premier, Swiftplay พร้อมห้องเสียงคอลไทยในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น Valorant", lead="หาตี้วาโลที่แรงค์ใกล้กัน ตำแหน่งครบ นิสัยเข้ากัน แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องลงโปรแกรมเพิ่ม",
  cta="เปิดหน้า Valorant",
  body=[("หาตี้ Valorant บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีและใส่แรงค์ของคุณ</b> ใส่ชื่อในเกม (ชื่อ#แท็ก) แรงค์ ตำแหน่งที่ถนัด เช่น Duelist, Controller, Initiator, Sentinel และสไตล์การเล่น</li><li><b>เลือกโหมด</b> Competitive (Ranked), Unrated, Swiftplay, Premier, Spike Rush, Deathmatch หรือ Custom</li><li><b>เข้าห้องที่เปิดอยู่ หรือสร้างห้องเอง</b> ตั้งช่วงแรงค์ ตำแหน่งที่ขาด อายุ และนิสัยที่อยากได้ แล้วรอคนเข้า</li><li><b>คุยเสียงในห้อง แล้วแอดกันในเกม</b> ห้องเสียงตัดเสียงรบกวนให้ มีช่องแปะโค้ดปาร์ตี้ในเกม</li></ol>"),
    ("ทำไมหาตี้ผ่านเว็บดีกว่าโซโล่คิว",
     "<p>โซโล่คิวมักเจอเพื่อนร่วมทีมที่ไม่คุย ไม่คอล หรือ toxic การหาตี้ล่วงหน้าทำให้รู้ตั้งแต่ก่อนเล่นว่าเพื่อนแรงค์อะไร เล่นตำแหน่งไหน เปิดไมค์ไหม และตั้งใจเล่นแค่ไหน บน GameZone ทุกคนมีโปรไฟล์ที่บอกแรงค์ ตำแหน่ง ช่วงเวลาที่เล่น และสไตล์การเล่น เลือกคนที่เข้ากับคุณได้ก่อนเข้าเกม</p>"),
    ("เลือกเพื่อนร่วมทีมตามแรงค์",
     "<p>Valorant มีแรงค์ Iron, Bronze, Silver, Gold, Platinum, Diamond, Ascendant, Immortal และ Radiant การเล่น Competitive กับเพื่อนต้องอยู่ในช่วงแรงค์ที่เกมอนุญาต ห้องบน GameZone ตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ให้ก่อนเข้าห้อง ถ้าอยากเล่นชิลๆ ไม่สนแรงค์ ลองโหมด Unrated หรือ Swiftplay</p>"),
    ("ไม่มีคนออนไลน์ตอนนี้? ตั้งประกาศหาตี้ล่วงหน้า",
     "<p>ตั้งประกาศว่าจะเล่นคืนนี้หรือพรุ่งนี้กี่โมง ต้องการตำแหน่งไหน แรงค์ไหน คนอื่นกดขอเข้าตี้ได้ตลอด คุณได้แจ้งเตือนในมือถือ และก่อนเวลาเล่น 15 นาที ระบบเปิดห้องพร้อมห้องเสียงให้ทั้งตี้อัตโนมัติ</p>")],
  faq=[("หาเพื่อนเล่น Valorant ที่ไหนดี","GameZone เป็นเว็บหาเพื่อนเล่นเกมสำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียงในตัว ใช้ฟรี"),
       ("ต้องเสียเงินไหม","ไม่ต้อง สมัครและใช้หาตี้ได้ฟรีทั้งหมด"),
       ("เด็กอายุต่ำกว่า 18 ใช้ได้ไหม","ใช้ได้ตั้งแต่ 13 ปีขึ้นไป ระบบแยกผู้เล่นอายุต่ำกว่า 18 ปีกับผู้ใหญ่ออกจากกันอัตโนมัติ"),
       ("ต้องลงโปรแกรมไหม","ไม่ต้อง ใช้ผ่านเว็บเบราว์เซอร์ได้เลยทั้งมือถือและคอม หรือโหลดแอป Android และโปรแกรม Windows ได้"),
       ("คุยเสียงกับเพื่อนในเว็บได้ไหม","ได้ ทุกห้องมีห้องเสียงพร้อมระบบตัดเสียงรบกวน ไม่ต้องใช้ Discord")]),
 dict(slug="cs2", game="cs2", app="#cs2",
  title="หาเพื่อนเล่น CS2 หาตี้ Counter-Strike 2 ลง Premier 5 คน | GameZone",
  desc="หาเพื่อนเล่น CS2 หาตี้ Counter-Strike 2 ลง Premier, Competitive, Wingman ตามแรงค์และตำแหน่ง Entry, AWPer, Support, Lurker, IGL พร้อมห้องเสียงคอลไทยในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น CS2", lead="หาตี้ Counter-Strike 2 ที่แรงค์ใกล้กัน ตำแหน่งครบ คอลรู้เรื่อง แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องสุ่มเจอทีมไม่คุย",
  cta="เปิดหน้า CS2",
  body=[("หาตี้ CS2 บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งเช่น Entry Fragger, AWPer, Support, Lurker และ IGL ใส่ชื่อ Steam ไว้ให้เพื่อนแอด</li><li><b>เลือกโหมด</b> Premier, Competitive, Wingman 2v2, Deathmatch อุ่นมือ หรือห้อง FACEIT / Custom</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกตำแหน่งที่ยังขาด ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าล็อบบี้</b> ห้องเสียงตัดเสียงรบกวนให้ ไม่ต้องใช้ Discord</li></ol>"),
    ("ทำไมลง Premier เป็นตี้ดีกว่าโซโล่",
     "<p>ลงโซโล่มักเจอทีมไม่คอล ไม่ใช้ยูทิลิตี้ หรือ toxic การหาตี้ 5 คนที่ตกลงตำแหน่งกันก่อน เช่นใครจับ AWP ใครเป็น IGL ทำให้เล่นเป็นทีมได้จริง บน GameZone ทุกคนมีโปรไฟล์บอกแรงค์ ตำแหน่ง เวลาที่เล่น และสไตล์การเล่น เลือกคนที่เข้ากับคุณได้ก่อนเข้าเกม</p>"),
    ("เลือกเพื่อนตามแรงค์ CS2",
     "<p>บน GameZone แรงค์ CS2 ใช้ชั้นแรงค์ของโหมด Competitive ได้แก่ Silver, Gold Nova, Master Guardian, Distinguished Master Guardian, Legendary Eagle, Legendary Eagle Master, Supreme และ Global Elite ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง ถ้าเล่น Premier บอกคะแนน CS Rating ในชื่อห้องได้เลย</p>"),
    ("อยากเล่นตอนดึก แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่สนใจกดขอเข้าตี้ แล้วคุณได้แจ้งเตือนในมือถือ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น CS2 ที่ไหนดี","GameZone เป็นเว็บหาตี้ Counter-Strike 2 สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียงในตัว ใช้ฟรี"),
       ("หาคู่เล่น Wingman ได้ไหม","ได้ เลือกโหมด Wingman แล้วตั้งห้อง 2 คน หรือใช้จับคู่ด่วนเพื่อหาคู่ดูโอทันที"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด"),
       ("คุยเสียงในเว็บได้ไหม","ได้ ทุกห้องมีห้องเสียงพร้อมระบบตัดเสียงรบกวน ไม่ต้องใช้ Discord")]),
 dict(slug="lol", game="lol", app="#lol",
  title="หาเพื่อนเล่น LoL หาตี้ League of Legends ลง Flex 5 คน | GameZone",
  desc="หาเพื่อนเล่น League of Legends หาตี้ LoL ตามแรงค์และตำแหน่ง Top, Jungle, Mid, ADC และ Support พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น LoL", lead="หาตี้ League of Legends ที่แรงค์ใกล้กัน ตำแหน่งครบ แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องสุ่มเจอทีม",
  cta="เปิดหน้า LoL",
  body=[("หาตี้ LoL บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งใน LoL เช่น Top, Jungle, Mid, ADC และ Support</li><li><b>เลือกโหมด</b> Ranked Solo/Duo, Ranked Flex, Normal Draft, ARAM, Arena หรือ Clash</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกตำแหน่งที่ยังขาด ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้ คนที่เล่น LoL จะได้แจ้งเตือนทันทีที่มีห้องใหม่</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> ไม่ต้องใช้ Discord</li></ol>"),
    ("เลือกเพื่อนตามแรงค์ LoL",
     "<p>บน GameZone แรงค์ LoL ได้แก่ Iron, Bronze, Silver, Gold, Platinum, Emerald, Diamond, Master, Grandmaster และ Challenger ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะจริงจังหรือเล่นชิลก็เลือกห้องให้ตรงได้</p>"),
    ("อยากเล่นตอนดึก แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่เล่น LoL จะได้แจ้งเตือน และกดขอเข้าตี้ได้ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น LoL ที่ไหนดี","GameZone เป็นเว็บหาตี้ League of Legends สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ 5v5 ได้ไหม","ได้ สร้างห้องแล้วบอกตำแหน่งที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด")]),
 dict(slug="dota2", game="dota2", app="#dota2",
  title="หาเพื่อนเล่น Dota 2 หาตี้ Dota 2 ลงแรงค์ 5 คน | GameZone",
  desc="หาเพื่อนเล่น Dota 2 หาตี้ Dota 2 ตามแรงค์และตำแหน่ง Carry (Pos 1), Mid (Pos 2), Offlane (Pos 3), Soft Support (Pos 4) และ Hard Support (Pos 5) พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น Dota 2", lead="หาตี้ Dota 2 ที่แรงค์ใกล้กัน ตำแหน่งครบ แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องสุ่มเจอทีม",
  cta="เปิดหน้า Dota 2",
  body=[("หาตี้ Dota 2 บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งใน Dota 2 เช่น Carry (Pos 1), Mid (Pos 2), Offlane (Pos 3), Soft Support (Pos 4) และ Hard Support (Pos 5)</li><li><b>เลือกโหมด</b> Ranked All Pick, Unranked All Pick, Turbo, Ability Draft หรือ Custom Lobby</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกตำแหน่งที่ยังขาด ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้ คนที่เล่น Dota 2 จะได้แจ้งเตือนทันทีที่มีห้องใหม่</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> ไม่ต้องใช้ Discord</li></ol>"),
    ("เลือกเพื่อนตามแรงค์ Dota 2",
     "<p>บน GameZone แรงค์ Dota 2 ได้แก่ Herald, Guardian, Crusader, Archon, Legend, Ancient, Divine และ Immortal ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะจริงจังหรือเล่นชิลก็เลือกห้องให้ตรงได้</p>"),
    ("อยากเล่นตอนดึก แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่เล่น Dota 2 จะได้แจ้งเตือน และกดขอเข้าตี้ได้ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น Dota 2 ที่ไหนดี","GameZone เป็นเว็บหาตี้ Dota 2 สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ 5v5 ได้ไหม","ได้ สร้างห้องแล้วบอกตำแหน่งที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด")]),
 dict(slug="pubg", game="pubg", app="#pubg",
  title="หาเพื่อนเล่น PUBG หาตี้ PUBG ลงสควอด 4 คน | GameZone",
  desc="หาเพื่อนเล่น PUBG หาตี้ PUBG ตามแรงค์และตำแหน่ง Fragger, Support, Sniper, Scout และ IGL พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น PUBG", lead="หาตี้ PUBG ที่แรงค์ใกล้กัน ตำแหน่งครบ แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องสุ่มเจอทีม",
  cta="เปิดหน้า PUBG",
  body=[("หาตี้ PUBG บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งใน PUBG เช่น Fragger, Support, Sniper, Scout และ IGL</li><li><b>เลือกโหมด</b> Ranked Classic, Classic, Arena / TDM, โหมดอีเวนต์ หรือห้อง Custom / Scrim</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกตำแหน่งที่ยังขาด ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้ คนที่เล่น PUBG จะได้แจ้งเตือนทันทีที่มีห้องใหม่</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> ไม่ต้องใช้ Discord</li></ol>"),
    ("เลือกเพื่อนตามแรงค์ PUBG",
     "<p>บน GameZone แรงค์ PUBG ได้แก่ Bronze, Silver, Gold, Platinum, Diamond, Crown, Ace, Ace Master, Ace Dominator และ Conqueror ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะจริงจังหรือเล่นชิลก็เลือกห้องให้ตรงได้</p>"),
    ("อยากเล่นตอนดึก แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่เล่น PUBG จะได้แจ้งเตือน และกดขอเข้าตี้ได้ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น PUBG ที่ไหนดี","GameZone เป็นเว็บหาตี้ PUBG สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ สควอด 4 คน ได้ไหม","ได้ สร้างห้องแล้วบอกตำแหน่งที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด")]),
 dict(slug="apex", game="apex", app="#apex",
  title="หาเพื่อนเล่น Apex หาตี้ Apex Legends ลงแรงค์ทีม 3 คน | GameZone",
  desc="หาเพื่อนเล่น Apex Legends หาตี้ Apex ตามแรงค์และตำแหน่ง Assault, Skirmisher, Recon, Support และ Controller พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น Apex", lead="หาตี้ Apex Legends ที่แรงค์ใกล้กัน ตำแหน่งครบ แล้วคุยเสียงกันในเว็บได้เลย ไม่ต้องสุ่มเจอทีม",
  cta="เปิดหน้า Apex",
  body=[("หาตี้ Apex บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งใน Apex เช่น Assault, Skirmisher, Recon, Support และ Controller</li><li><b>เลือกโหมด</b> Ranked (Trios), Trios, Duos, Mixtape หรือ Private Match</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกตำแหน่งที่ยังขาด ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้ คนที่เล่น Apex จะได้แจ้งเตือนทันทีที่มีห้องใหม่</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> ไม่ต้องใช้ Discord</li></ol>"),
    ("เลือกเพื่อนตามแรงค์ Apex",
     "<p>บน GameZone แรงค์ Apex ได้แก่ Rookie, Bronze, Silver, Gold, Platinum, Diamond, Master และ Apex Predator ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะจริงจังหรือเล่นชิลก็เลือกห้องให้ตรงได้</p>"),
    ("อยากเล่นตอนดึก แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่เล่น Apex จะได้แจ้งเตือน และกดขอเข้าตี้ได้ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น Apex ที่ไหนดี","GameZone เป็นเว็บหาตี้ Apex Legends สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ ทีม 3 คน ได้ไหม","ได้ สร้างห้องแล้วบอกตำแหน่งที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด")]),
 dict(slug="rov", game="rov", app="#rov",
  title="หาเพื่อนเล่น RoV หาตี้ ROV ลงแรงค์ 5 คน | GameZone",
  desc="หาเพื่อนเล่น RoV หาตี้ ROV ลงแรงค์ตามดาวและตำแหน่ง Dark Slayer, Abyssal, Mid, Support, Jungle เปิดห้องหาตี้พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น RoV", lead="หาตี้ RoV ที่ตำแหน่งครบ แรงค์ใกล้กัน ลงแรงค์ด้วยกันไม่ต้องสุ่มเจอคนไม่เล่นตามเลน",
  cta="เปิดหน้า RoV",
  body=[("หาตี้ RoV บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับตำแหน่ง</b> ตำแหน่งหลักเช่น Dark Slayer Lane, Abyssal Dragon Lane, Mid Lane, Jungle และ Roam / Support</li><li><b>เลือกโหมด</b> Ranked Match, Normal Match หรือโหมดอื่นในเกม</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกได้ว่ายังขาดตำแหน่งไหน ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> แลกชื่อในเกมกันในห้องได้เลย</li></ol>"),
    ("ทำไมลงแรงค์กับตี้ดีกว่าสุ่ม",
     "<p>ปัญหาที่เจอบ่อยในการสุ่มคือแย่งเลน ไม่มีคนเล่น Support หรือเจอคนเล่นไม่ตามแผน การหาตี้ 5 คนที่ตกลงตำแหน่งกันก่อนช่วยให้ชนะง่ายขึ้นและเล่นสนุกกว่า บน GameZone ห้องบอกตำแหน่งที่ยังว่างไว้ชัดเจน คนที่เข้ามาจะรู้ทันทีว่าต้องเล่นตำแหน่งไหน</p>"),
    ("เลือกเพื่อนตามแรงค์ RoV",
     "<p>บน GameZone แรงค์ RoV แบ่งเป็น Bronze, Silver, Gold, Platinum, Diamond, Commander และ Conqueror ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะเก็บดาวจริงจังหรือเล่นชิลๆ ก็เลือกห้องให้ตรงกับที่ต้องการได้</p>"),
    ("อยากเล่นตอนเย็น แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา ตำแหน่ง และแรงค์ที่ต้องการ คนที่สนใจกดขอเข้าตี้ แล้วคุณได้แจ้งเตือนในมือถือ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น RoV ที่ไหนดี","GameZone เป็นเว็บหาตี้ RoV สำหรับคนไทย เลือกเพื่อนตามแรงค์ ตำแหน่ง และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ 5 คนลงแรงค์ได้ไหม","ได้ สร้างห้อง 5 คนแล้วบอกตำแหน่งที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด"),
       ("ใช้ในมือถือได้ไหม","ได้ ใช้ผ่านเบราว์เซอร์ในมือถือ หรือโหลดแอป Android ได้ที่หน้าดาวน์โหลดแอป")]),
 dict(slug="mlbb", game="mlbb", app="#mlbb",
  title="หาเพื่อนเล่น MLBB หาตี้ Mobile Legends ลงแรงค์ 5 คน | GameZone",
  desc="หาเพื่อนเล่น Mobile Legends: Bang Bang หาตี้ MLBB ลงแรงค์ตามตำแหน่ง EXP Lane, Gold Lane, Mid Lane, Jungle, Roam เปิดห้องหาตี้พร้อมห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น MLBB", lead="หาตี้ Mobile Legends ที่เลนครบ แรงค์ใกล้กัน ลงแรงค์ด้วยกันไม่ต้องสุ่มเจอคนแย่งเลน",
  cta="เปิดหน้า Mobile Legends",
  body=[("หาตี้ MLBB บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่แรงค์กับเลน</b> เลนหลักใน MLBB คือ EXP Lane, Gold Lane, Mid Lane, Jungle และ Roam ใส่ชื่อในเกมไว้ให้เพื่อนแอดได้</li><li><b>เลือกโหมด</b> Ranked, Classic, Brawl, โหมดอีเวนต์ หรือห้อง Custom ไว้ซ้อมสกริม</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกได้ว่ายังขาดเลนไหน ตั้งช่วงแรงค์ อายุ และนิสัยที่อยากได้</li><li><b>คุยเสียงในห้อง แล้วชวนเข้าเกม</b> แลกชื่อในเกมกันในห้องได้เลย</li></ol>"),
    ("ทำไมลงแรงค์เป็นตี้ดีกว่าสุ่ม",
     "<p>ปัญหาที่เจอบ่อยตอนสุ่มคือแย่งเลน ไม่มีใครยอมเล่น Roam หรือเจอคนไม่ตามทีม การหาตี้ 5 คนที่ตกลงเลนกันก่อนช่วยให้เล่นเป็นทีมได้ดีกว่า ห้องบน GameZone บอกเลนที่ยังว่างไว้ชัดเจน คนที่เข้ามาจะรู้ทันทีว่าต้องเล่นเลนไหน</p>"),
    ("เลือกเพื่อนตามแรงค์ MLBB",
     "<p>บน GameZone แรงค์ MLBB แบ่งเป็น Warrior, Elite, Master, Grandmaster, Epic, Legend, Mythic, Mythical Honor, Mythical Glory และ Mythical Immortal ห้องตั้งช่วงแรงค์ได้ ระบบเช็กแรงค์จากโปรไฟล์ก่อนเข้าห้อง จะดันแรงค์จริงจังหรือเล่น Classic ชิลๆ ก็เลือกห้องให้ตรงได้</p>"),
    ("อยากเล่นตอนเย็น แต่ตอนนี้ยังไม่มีใคร",
     "<p>ตั้งประกาศหาตี้ล่วงหน้าไว้ได้ บอกเวลา เลน และแรงค์ที่ต้องการ คนที่สนใจกดขอเข้าตี้ แล้วคุณได้แจ้งเตือนในมือถือ ก่อนเวลาเล่น 15 นาทีระบบเปิดห้องเสียงให้ทั้งตี้</p>")],
  faq=[("หาเพื่อนเล่น MLBB ที่ไหนดี","GameZone เป็นเว็บหาตี้ Mobile Legends สำหรับคนไทย เลือกเพื่อนตามแรงค์ เลน และนิสัยได้ มีห้องแชทและห้องเสียง ใช้ฟรี"),
       ("หาตี้ 5 คนลงแรงค์ได้ไหม","ได้ สร้างห้อง 5 คนแล้วบอกเลนที่ยังขาด หรือเข้าห้องที่มีคนเปิดรอไว้"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด"),
       ("ใช้ในมือถือได้ไหม","ได้ ใช้ผ่านเบราว์เซอร์ในมือถือ หรือโหลดแอป Android ได้ที่หน้าดาวน์โหลดแอป")]),
 dict(slug="roblox", game="roblox", app="#roblox",
  title="หาเพื่อนเล่น Roblox หาคนเล่นแมพด้วย Blox Fruits, Doors และแมพสยองขวัญ | GameZone",
  desc="หาเพื่อนเล่น Roblox หาคนเล่นแมพเดียวกัน Blox Fruits, Doors, แมพสยองขวัญ ใส่ลิงก์แมพแล้วชวนเพื่อนเข้าห้องเสียงในเว็บ ใช้ฟรี",
  h1="หาเพื่อนเล่น Roblox", lead="หาคนเล่นแมพเดียวกัน ฟาร์มด้วยกัน หรือเล่นแมพสยองขวัญเป็นทีม ใส่ลิงก์แมพแล้วชวนเข้าห้องได้ทันที",
  cta="เปิดหน้า Roblox",
  body=[("หาเพื่อนเล่น Roblox บน GameZone ยังไง",
     "<ol><li><b>สมัครฟรีแล้วใส่ชื่อผู้ใช้ Roblox</b> เพื่อนในห้องจะแอดคุณใน Roblox ได้เลย</li><li><b>เลือกแมพ</b> เช่น Blox Fruits, Doors, Brookhaven, Grow a Garden หรือแมพไหนก็ได้ ใส่ลิงก์แมพจากเว็บหรือแอป Roblox ระบบดึงชื่อแมพให้อัตโนมัติ</li><li><b>เข้าห้องหรือสร้างห้องเอง</b> บอกว่าจะเล่นแบบไหน ฟาร์ม เคลียร์ด่าน หรือเล่นชิลๆ</li><li><b>คุยเสียงในห้องระหว่างเล่น</b> ไม่ต้องใช้แอปอื่น</li></ol>"),
    ("ปลอดภัยสำหรับผู้เล่นอายุน้อย",
     "<p>ผู้เล่น Roblox หลายคนอายุยังน้อย GameZone ให้ใช้ได้ตั้งแต่ 13 ปีขึ้นไป และแยกผู้เล่นอายุต่ำกว่า 18 ปีกับผู้ใหญ่ออกจากกันในห้องอัตโนมัติ มีปุ่มรายงานและบล็อกผู้เล่นทุกที่ ไม่ควรให้รหัสผ่านหรือข้อมูลส่วนตัวกับใคร</p>"),
    ("ตั้งประกาศชวนเพื่อนเล่นล่วงหน้า",
     "<p>อยากเล่นแมพสยองขวัญคืนนี้ 4 คน ตั้งประกาศบอกเวลาและแมพไว้ได้ คนที่สนใจกดขอเข้าตี้ คุณได้แจ้งเตือน และระบบเปิดห้องให้ทั้งตี้ก่อนเวลาเล่น 15 นาที</p>")],
  faq=[("หาเพื่อนเล่น Roblox ที่ไหนได้บ้าง","GameZone เป็นเว็บหาเพื่อนเล่นเกมของคนไทย มีห้อง Roblox แยกตามแมพ ใส่ลิงก์แมพและชื่อผู้ใช้ Roblox ให้เพื่อนแอดได้ ใช้ฟรี"),
       ("อายุเท่าไรถึงใช้ได้","13 ปีขึ้นไป ผู้เล่นอายุต่ำกว่า 18 ปีจะไม่ถูกจับคู่กับผู้ใหญ่"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรีทั้งหมด")]),
 dict(slug="party", game=None, app="#parties",
  title="หาตี้ล่วงหน้า ตั้งประกาศหาเพื่อนเล่นเกมคืนนี้ Valorant RoV Roblox | GameZone",
  desc="ตั้งประกาศหาตี้ล่วงหน้าได้ถึง 3 วัน บอกเวลา แรงค์ ตำแหน่ง คนอื่นกดขอเข้าตี้ได้ตลอด แจ้งเตือนในมือถือ และเปิดห้องเสียงให้ก่อนเล่น 15 นาที",
  h1="หาตี้ล่วงหน้า", lead="ไม่ต้องออนไลน์รอพร้อมกัน ตั้งประกาศว่าจะเล่นกี่โมง แล้วรอรับแจ้งเตือนเมื่อมีคนขอเข้าตี้",
  cta="ดูประกาศหาตี้ทั้งหมด",
  body=[("ใช้งานยังไง",
     "<ol><li><b>ตั้งประกาศ</b> เลือกเกม เวลาเล่น (ล่วงหน้าได้ถึง 3 วัน) จำนวนคน แรงค์ ตำแหน่งที่ต้องการ และนิสัยที่อยากได้</li><li><b>คนอื่นกดขอเข้าตี้</b> ได้ตลอดจนถึงเวลาเล่น คุณได้แจ้งเตือนทันทีแล้วเลือกเองว่าจะรับใคร</li><li><b>ก่อนเวลาเล่น 15 นาที</b> ระบบเปิดห้องพร้อมห้องเสียงให้ทุกคนในตี้ และแจ้งเตือนทุกคน</li></ol>"),
    ("เหมาะกับใคร",
     "<p>คนที่ทำงานหรือเรียนทั้งวันแล้วอยากเล่นตอนกลางคืน คนที่อยากหาตี้ประจำไว้ซ้อมทุกสัปดาห์ หรือคนที่อยากหาเพื่อนเล่นแมพเดียวกันใน Roblox ตั้งประกาศไว้ตั้งแต่เช้า ตกเย็นก็ได้ตี้พร้อมเล่น</p>"),
    ("เปิดแจ้งเตือนไว้ จะไม่พลาดคำขอ",
     "<p>เปิดแจ้งเตือนในหน้าตั้งค่าครั้งเดียว ระบบเด้งแจ้งเตือนในมือถือหรือคอมเมื่อมีคนขอเข้าตี้ เมื่อคุณได้รับเข้าตี้ และเมื่อห้องเปิด แม้ไม่ได้เปิดเว็บค้างไว้</p>")],
  faq=[("ตั้งประกาศล่วงหน้าได้นานแค่ไหน","ได้สูงสุด 3 วัน และต้องห่างจากตอนนี้อย่างน้อย 10 นาที"),
       ("ตั้งได้กี่ประกาศ","พร้อมกันได้สูงสุด 3 ประกาศต่อบัญชี"),
       ("ต้องเสียเงินไหม","ไม่ต้อง ใช้ฟรี")]),
 dict(slug="quick-match", game=None, app="#quick",
  title="จับคู่หาเพื่อนเล่นเกมทันที ไม่ต้องสมัคร Valorant RoV Roblox | GameZone",
  desc="จับคู่ด่วนกับคนที่อยากเล่นเกมเดียวกัน แรงค์ใกล้กัน แชทแบบไม่เปิดเผยตัวตน แลกชื่อในเกมแล้วเข้าเกมได้เลย ไม่ต้องสมัครสมาชิก",
  h1="จับคู่ด่วน หาเพื่อนเล่นทันที", lead="เลือกเกม โหมด และแรงค์ ระบบจับคู่กับผู้เล่นที่อยากเล่นแบบเดียวกัน ไม่ต้องสมัครก็เริ่มได้",
  cta="เริ่มจับคู่ด่วน",
  body=[("ทำงานยังไง",
     "<ol><li><b>เลือกเกม โหมด สไตล์การเล่น</b> ชิลหรือจริงจัง และแรงค์ของคุณ</li><li><b>ระบบจับคู่</b> กับคนที่แรงค์ห่างไม่เกิน 1 ขั้น</li><li><b>แชทกันแบบไม่เปิดเผยตัวตน</b> ถ้าคุยถูกคอก็แลกชื่อในเกมแล้วเข้าเกมด้วยกัน ไม่ถูกใจกดหาคนถัดไปหรือรายงานได้</li></ol>"),
    ("ปลอดภัยแค่ไหน",
     "<p>ผู้เล่นอายุต่ำกว่า 18 ปีจะไม่ถูกจับคู่กับผู้ใหญ่ ชื่อและโปรไฟล์ของคุณถูกซ่อนไว้จนกว่าคุณจะเลือกโชว์เอง มีปุ่มรายงานในทุกแชท ห้ามให้รหัสผ่านหรือข้อมูลส่วนตัวกับใคร</p>")],
  faq=[("ต้องสมัครสมาชิกไหม","ไม่ต้อง เริ่มจับคู่ได้เลยในฐานะผู้เยี่ยมชม แต่ถ้าสมัครจะเข้าห้องเสียงและแอดเพื่อนได้"),
       ("จับคู่ได้เกมอะไรบ้าง","Valorant, CS2, RoV, MLBB, LoL, Dota 2, PUBG, Apex Legends และ Roblox")]),
 dict(slug="tournament", game=None, app="#tournament",
  title="ทัวร์นาเมนต์ Valorant ฟรี แข่งรายวันและซีซั่น ลงทะเบียนทีม | GameZone",
  desc="ลงแข่ง Valorant ฟรีบน GameZone มีทัวร์นาเมนต์แบ่งดิวิชันตามแรงค์ Gold, Platinum, Diamond และแข่ง BO3 รายวันทุกวันเวลา 18:00 พร้อมรางวัล",
  h1="ทัวร์นาเมนต์ Valorant", lead="ลงแข่งฟรีทั้งแบบซีซั่นและแข่งรายวัน สร้างทีม ชวนเพื่อนด้วยโค้ดทีม แล้วลุ้นรางวัล",
  cta="ดูทัวร์นาเมนต์",
  body=[("แข่งรายวัน",
     "<p>แข่ง Valorant แบบ BO3 (ชนะ 2 ใน 3 แมพ) วันละ 1 คู่ เวลา 18:00 น. ไม่จำกัดแรงค์ สองทีมแรกที่สมัครวันไหนได้แข่งวันนั้น ทีมที่ชนะได้ GZ Point หารกันตามจำนวนผู้เล่น</p>"),
    ("ทัวร์นาเมนต์ซีซั่น",
     "<p>แบ่งดิวิชันตามแรงค์ Gold, Platinum และ Diamond ดิวิชันละ 6 ทีม แข่ง BO3 วันละ 1 คู่ เริ่มแข่ง 7 วันหลังทีมครบทุกสาย ลงทะเบียนฟรี สร้างทีมในฐานะหัวหน้า แล้วส่งโค้ดทีมให้เพื่อน</p>"),
    ("ยังไม่มีทีม?",
     "<p>หาเพื่อนร่วมทีมได้จากห้องหาตี้ Valorant หรือตั้งประกาศหาตี้ล่วงหน้าว่ากำลังหาทีมลงแข่ง</p>")],
  faq=[("ลงแข่งเสียเงินไหม","ไม่เสีย ลงทะเบียนฟรี"),("ต้องมีกี่คน","ผู้เล่นหลัก 5 คน มีตัวสำรองได้ 1 คน และโค้ช 1 คน")]),
 dict(slug="hire", game=None, app="#hire",
  title="จ้างเพื่อนเล่นเกม หาคนเล่นเกมด้วย Valorant RoV Roblox (18+) | GameZone",
  desc="จ้างเพื่อนเล่นเกมที่ผ่านการอนุมัติจากแอดมิน ดูราคา รีวิว และเกมที่รับเล่น จ่ายผ่าน PromptPay ในแชท สำหรับผู้ใช้อายุ 18 ปีขึ้นไป",
  h1="จ้างเพื่อนเล่นเกม", lead="อยากมีคนเล่นด้วยตอนนี้เลย เลือกเพื่อนเล่นที่แอดมินอนุมัติแล้ว ดูราคาและรีวิวก่อนจ้าง",
  cta="ดูรายชื่อเพื่อนเล่น",
  body=[("จ้างยังไง",
     "<ol><li><b>เลือกเพื่อนเล่น</b> ดูรูป ราคาต่อชั่วโมงหรือต่อเกม เกมที่รับ เวลาที่ว่าง และรีวิว</li><li><b>ส่งคำขอจ้าง</b> บอกจำนวนชั่วโมงหรือเกมและเวลาที่อยากเล่น</li><li><b>คุยและจ่ายในแชทของออเดอร์</b> ผ่าน PromptPay หรือบัญชีที่เพื่อนเล่นตั้งไว้ แนบสลิปในแชท</li><li><b>เล่นเสร็จแล้วให้รีวิว</b> มีปุ่มรายงานถ้าเกิดปัญหา</li></ol>"),
    ("อยากรับจ้างเล่นเกม",
     "<p>สมัครเป็นเพื่อนเล่นได้ ตั้งราคาเอง ใส่รูป เกมที่รับ และเวลาที่ว่าง แอดมินตรวจและอนุมัติก่อนขึ้นรายชื่อ ข้อมูลติดต่อจริงแอดมินเท่านั้นที่เห็น</p>"),
    ("กติกาสำคัญ",
     "<p>ทั้งผู้จ้างและผู้รับจ้างต้องอายุ 18 ปีขึ้นไป ห้ามรับจ้างไต่แรงค์ด้วยการเล่นบัญชีของคนอื่น (ผิดกติกาของเกม) GameZone ไม่ได้ถือเงินแทน การจ่ายเงินเป็นการโอนตรงระหว่างผู้ใช้</p>")],
  faq=[("ต้องอายุเท่าไร","18 ปีขึ้นไป ทั้งผู้จ้างและผู้รับจ้าง"),("จ่ายเงินยังไง","โอนตรงให้เพื่อนเล่นผ่าน PromptPay, คิวอาร์ หรือบัญชีธนาคารที่เขาตั้งไว้ แล้วแนบสลิปในแชท")]),
]

CSS = """:root{--paper:#F3EADB;--card:#FBF6EC;--ink:#3B2F2F;--soft:#7A6A62;--coral:#EF7A5E;--mustard:#E2B04A;--nav:#3B2F2F}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:"IBM Plex Sans Thai","IBM Plex Sans","Leelawadee UI","Noto Sans Thai",system-ui,sans-serif;line-height:1.65}
a{color:inherit}.w{max-width:960px;margin:0 auto;padding:0 18px}
header{background:var(--nav);margin:14px auto 0;border-radius:18px;display:flex;align-items:center;gap:10px;padding:10px 14px;flex-wrap:wrap}
header .logo{font-family:"Bowlby One","Arial Black",sans-serif;color:#F3EADB;text-decoration:none;font-size:19px;text-shadow:2px 2px 0 var(--coral);padding:4px 8px}
header nav{display:flex;gap:4px;flex-wrap:wrap;flex:1}header nav a{color:#D8CABB;text-decoration:none;font-size:14px;padding:6px 10px;border-radius:9px}header nav a:hover,header nav a[aria-current]{background:#55453F;color:#F3EADB}
.btn{display:inline-block;background:var(--coral);color:#fff;font-weight:700;text-decoration:none;padding:12px 22px;border-radius:999px;border:2px solid var(--ink);box-shadow:3px 3px 0 var(--ink)}.btn.ghost{background:var(--card);color:var(--ink)}
.hero{padding:46px 0 18px}.hero .eb{font-family:"IBM Plex Mono",monospace;letter-spacing:.12em;text-transform:uppercase;font-size:13px;color:var(--soft)}
h1{font-size:clamp(32px,6vw,54px);line-height:1.15;margin:8px 0 12px}h2{font-size:26px;margin:34px 0 10px}
.lead{font-size:19px;color:#5B4B45;max-width:720px}.ctas{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 8px}
.card{background:var(--card);border:2px solid var(--ink);border-radius:18px;box-shadow:5px 5px 0 var(--ink);padding:18px 20px;margin:18px 0}
.rooms{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin-top:10px}
.room{display:block;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:12px 14px;text-decoration:none}.room b{display:block}.room span{font-size:13px;color:var(--soft)}
ol{padding-left:22px}li{margin:6px 0}details{background:var(--card);border:2px solid var(--ink);border-radius:14px;padding:12px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
footer{margin:46px 0 30px;font-size:14px;color:var(--soft)}footer nav{display:flex;flex-wrap:wrap;gap:6px 14px;margin-bottom:8px}
.mono{font-family:"IBM Plex Mono",monospace;font-size:13px;color:var(--soft)}
@media (max-width:700px){header nav{flex-basis:100%;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}header nav a{white-space:nowrap}}"""

LIVE_JS = """<script>
(async()=>{ const box=document.getElementById('live'); if(!box) return; const g=box.dataset.game;
 try{ let url='%s/rest/v1/rooms?select=id,title,mode,size,game,stream_on,room_members(user_id,left_at)&order=created_at.desc&limit=30'; if(g) url+='&game=eq.'+g;
  const r=await fetch(url,{headers:{apikey:'%s'}}); const rows=await r.json();
  const open=(rows||[]).map(x=>({...x,n:(x.room_members||[]).filter(m=>!m.left_at).length})).filter(x=>x.n>0&&x.n<x.size).slice(0,6);
  const esc=s=>String(s).replace(/[&<>\"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]));
  box.innerHTML = open.length ? '<div class=\"rooms\">'+open.map(x=>'<a class=\"room\" href=\"/'+(box.dataset.q||'')+'#r-'+x.id+'\"><b>'+(x.stream_on?'🎥 ':'')+esc(x.title)+'</b><span>'+esc((x.game||'').toUpperCase())+' · '+esc(x.mode)+' · '+x.n+'/'+x.size+' '+box.dataset.ppl+'</span></a>').join('')+'</div>'
   : '<p>'+box.dataset.none+'</p>';
 }catch(e){ box.innerHTML='<p>'+box.dataset.err+'</p>'; } })();
</script>""" % (SB_URL, SB_KEY)

INTL = {l:I.pages(l) for l in ("en","fil")}
BOTH = {p["slug"] for p in INTL["en"]}
HL = {"th":"th","en":"en","fil":"tl"}  # hreflang wants the two-letter code for Filipino
def path(lang, slug): return "/" + (lang+"/" if lang!="th" else "") + (slug+"/" if slug else "")
def alternates(slug):
    if slug not in BOTH: return ""
    return "".join(f'<link rel="alternate" hreflang="{HL[l]}" href="{SITE}{path(l,slug)}">\n' for l in HL) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{path("en",slug)}">\n'

def page(p):
    L = p.get("lang","th"); u = I.UI[L]; e = html.escape; url = SITE + path(L,p["slug"]); q = "" if L=="th" else f"?lang={L}"
    img = f"{SITE}/og/{L}-{p['slug'] or 'home'}.png"
    nav = "".join(f'<a href="{path(L,s)}"{" aria-current=page" if s==p["slug"] else ""}>{e(l)}</a>' for s,l in (NAV if L=="th" else I.nav(L)))
    langs = "".join(f'<a href="{path(l,p["slug"])}" hreflang="{HL[l]}" lang="{l}">{n}</a>' for l,n in (("th","ไทย"),("en","English"),("fil","Filipino")) if l!=L) if p["slug"] in BOTH else ""
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":x,"acceptedAnswer":{"@type":"Answer","text":a}} for x,a in p["faq"]]}
    bc = [("GameZone",SITE+path(L,""))] + ([(p["h1"],url)] if p["slug"] else [])
    bc_ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate(bc)]}
    body = "".join(f"<h2>{e(h)}</h2>{c}" for h,c in p["body"])
    faq = "".join(f"<details><summary>{e(x)}</summary><p>{e(a)}</p></details>" for x,a in p["faq"])
    live = f'<section class="card"><h2 style="margin-top:0">{u["live"]}</h2><div id="live" data-game="{p["game"] or ""}" data-q="{q}" data-ppl="{e(u["ppl"])}" data-none="{e(u["none"])}" data-err="{e(u["err"])}"><p class="mono">{u["load"]}</p></div></section>{LIVE_JS}' if p["slug"] not in ("hire","tournament") else ""
    return f"""<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
{alternates(p['slug'])}<meta property="og:type" content="website"><meta property="og:site_name" content="GameZone"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/icon-180.png"><meta name="theme-color" content="#3B2F2F">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Thai:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/seo.css">
<script type="application/ld+json">{json.dumps(faq_ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc_ld,ensure_ascii=False)}</script>
</head><body><div class="w">
<header><a class="logo" href="{path(L,"") if L!="th" else "/"}">GameZone</a><nav aria-label="{u["main"]}">{nav}</nav></header>
<main><section class="hero"><span class="eb">GameZone · {u["eb"]}</span><h1>{e(p['h1'])}</h1><p class="lead">{e(p['lead'])}</p>
<div class="ctas"><a class="btn" href="/{q}{p['app']}">{e(p['cta'])}</a><a class="btn ghost" href="/{q}#parties">{u["post"]}</a></div></section>
{live}
{body}
<h2>{u["faq"]}</h2>{faq}
<div class="ctas" style="margin-top:30px"><a class="btn" href="/{q}{p['app']}">{e(p['cta'])}</a></div></main>
<footer><nav>{nav}<a href="/{q}#app">{u["app"]}</a><a href="/{q}#privacy">{u["priv"]}</a>{langs}</nav><span>© GameZone · joingamezone.com · {u["foot"]}</span></footer>
</div></body></html>
"""

def main():
    open(os.path.join(ROOT,"seo.css"),"w").write(CSS)
    allp = PAGES + INTL["en"] + INTL["fil"]
    for p in allp:
        d = os.path.join(ROOT, path(p.get("lang","th"),p["slug"]).strip("/")); os.makedirs(d,exist_ok=True)
        open(os.path.join(d,"index.html"),"w").write(page(p))
    # titles for tools/build_og.py, which draws the share pictures
    json.dump([["th-home","หาเพื่อนเล่นเกม","จับคู่ตามแรงค์ ตำแหน่ง และนิสัย มีห้องเสียงในตัว","th"]] + [[f"{p.get('lang','th')}-{p['slug'] or 'home'}",p["h1"],p["lead"],p.get("lang","th")] for p in allp], open("/tmp/og.json","w"), ensure_ascii=False)
    urls = [("/","1.0","weekly","")] + [(path(p.get("lang","th"),p["slug"]),"0.8","weekly",p["slug"]) for p in allp] + [("/streamer/","0.6","monthly",None)]
    alt = lambda s: "" if s not in BOTH else "".join(f'<xhtml:link rel="alternate" hreflang="{HL[l]}" href="{SITE}{path(l,s)}"/>' for l in HL) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{path("en",s)}"/>'
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority>{alt(s)}</url>\n" for u,pr,c,s in urls) + "</urlset>\n"
    open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
    print("built", len(allp), "pages")
main()
