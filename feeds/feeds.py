"""Локальный набор учебных ответов. Python 3.10+. Каталоги с диска не раздаёт."""
import argparse, io, json, re, struct, zipfile, zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("origin", nargs="?", default="http://127.0.0.1:18764")
base = parser.parse_args().origin.rstrip("/")
if base != "http://127.0.0.1:18764" and not re.fullmatch(r"https://[a-zA-Z0-9.-]+", base):
    parser.error("Нужен HTTPS-адрес без пути, токена и параметров")
routes = {}

def put(path, mime, body):
    if isinstance(body, str):
        body = body.encode()
    routes["/" + path] = (mime, body)

def data(path, value):
    put(path, "application/json", json.dumps(value, ensure_ascii=False, indent=2))

def png(rgb):
    def part(tag, content):
        return struct.pack(">I", len(content)) + tag + content + struct.pack(">I", zlib.crc32(tag + content))
    return (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", 256, 256, 8, 2, 0, 0, 0))
            + part(b"IDAT", zlib.compress((b"\0" + rgb*256)*256)) + part(b"IEND", b""))

txt = "text/plain; charset=utf-8"
xml = "application/xml"
html = "text/html; charset=utf-8"
put("ready", txt, "exchange-25 " + base + "\n")
put("product/a.png", "image/png", png(bytes((23,167,197))))
for stage, origin in [("old", "http://localhost:9000"), ("new", base)]:
    put(f"shop/{stage}.xml", xml, f'<offers><offer id="A4"><name>Папка</name><picture>{origin}/product/a.png</picture></offer></offers>')
put("variants.tsv", "text/tab-separated-values", "id\titem_group_id\tcolor\tsize\nA1\tMUG\tred\tS\nA2\tMUG\tred\tM\nA2\tMUG\tblue\tM\nA4\tMUG\tred\tM\n")
put("wholesale.csv", "text/csv; charset=windows-1251", 'sku;title;price\r\nA17;"Шайба; сталь";14,50\r\n'.encode("cp1251"))
put("shipping.xml", xml, '<Batch xmlns="urn:demo:ship:2" xmlns:a="urn:demo:archive"><Item id="Q7"><Qty>8</Qty></Item><a:Item id="X"/></Batch>')
buf = io.BytesIO()
with zipfile.ZipFile(buf,"w") as z:
    z.writestr("items.csv","id,file\nM1,docs/one.txt\nM2,docs/two.txt\nM3,docs/two.txt\n")
    z.writestr("docs/one.txt","M1")
    z.writestr("docs/old.txt","M0")
put("docs.zip", "application/zip", buf.getvalue())
put("nested.json", "application/json", '{"order":"W8","delivery":{"city":"Томск","city":"Омск"}}')
for v in [17,18]:
    for kind in ["stock","price"]:
        data(f"s/{v}/{kind}", {"batch": v, "sku":"J2", kind: (35 if v == 17 else 40) if kind=="price" else (10 if v == 17 else 0)})
data("s/index", {"batch":18,"price":"/s/18/price","stock":"/s/18/stock"})
put("march.xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",(here/"march.xlsx").read_bytes())
for n, heading in enumerate(["Смена", "Смена в пятницу", "Смена в пятницу"],1):
    guid = "shift-42" if n != 2 else "shift-42-edited"
    put(f"news/{n}.rss","application/rss+xml",f'<rss version="2.0"><channel><title>Студия</title><link>{base}/</link><description>Новости</description><item><title>{heading}</title><guid isPermaLink="false">{guid}</guid></item></channel></rss>')
def cal(path, rows):
    put(path,"text/calendar; charset=utf-8",("\n".join(["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Demo//RU",rows,"END:VCALENDAR",""])).replace("\n","\r\n"))
def event(uid, name, rows):
    return f"BEGIN:VEVENT\nUID:{uid}@example.invalid\nDTSTAMP:20260901T090000Z\nSUMMARY:{name}\n{rows}\nEND:VEVENT"
cal("expo.ics",event("expo","Ярмарка","DTSTART;VALUE=DATE:20261010\nDTEND;VALUE=DATE:20261012"))
cal("club.ics",event("club","Клуб","DTSTART:20261005T090000Z\nDURATION:PT1H\nRRULE:FREQ=WEEKLY;COUNT=3")+"\n"+event("club","Клуб позже","RECURRENCE-ID:20261012T090000Z\nDTSTART:20261012T120000Z\nDURATION:PT1H"))
data("points.geojson",{"type":"FeatureCollection","features":[{"type":"Feature","properties":{"shop":key},"geometry":{"type":"Point","coordinates":xy}} for key,xy in [("A",[37.6,55.75]),("B",[55.76,37.61]),("C",[39.7,54.6])]]})
put("stop_times.txt","text/csv","trip_id,arrival_time,departure_time,stop_id,stop_sequence\nN2,23:50:00,23:50:00,X,1\nN2,24:12:00,24:13:00,Y,2\nN2,25:05:00,25:05:00,Z,3\n")
import base64
pdf = (here/"label.pdf").read_bytes()
data("labels/24",{"filename":"L24.pdf","media":"application/pdf","bytes":len(pdf),"content":base64.b64encode(pdf).decode()})
for path,ref in [("old","/models/price.json"),("new","./models/price.json")]:
    data(f"api/docs/{path}.json",{"openapi":"3.1.1","info":{"title":"Trial","version":"1"},"paths":{},"components":{"schemas":{"Price":{"$ref":ref}}}})
data("api/docs/models/price.json",{"type":"integer","minimum":0})
data("lang/ru",{"order":"Заказ {id} от {date}","paid":"Оплачено {sum} ₽","address":"Адрес"})
data("lang/en",{"order":"On {date} order {id}","paid":"Paid {total} RUB","city":"City"})
put("build.xml",xml,'<testsuites tests="3" failures="1"><testsuite name="Cart" tests="3" failures="1"><testcase classname="Cash" name="buy"/><testcase classname="Card" name="buy"><failure>wrong total</failure></testcase><testcase classname="Card" name="refund"><skipped/></testcase></testsuite></testsuites>')
for variant,sep in [("old",","),("new",".")]:
    put("cc/"+variant+".vtt","text/vtt; charset=utf-8", f"WEBVTT\n\n00:00:00{sep}250 --> 00:00:01{sep}750\nВыберите дату\n")
    put("cc/"+variant,html, f'<meta charset=utf-8><title>Титры</title><track id=t kind=captions src="{variant}.vtt"><p id=r>Загрузка</p><script>const e=document.querySelector("track");const v=document.createElement("video");v.append(e);document.body.append(v);e.onload=()=>{{let c=e.track.cues;document.querySelector("p").textContent=c.length?c[0].text+" "+c[0].startTime+"…"+c[0].endTime:"0 cues"}};e.onerror=()=>document.querySelector("p").textContent="Ошибка загрузки";e.track.mode="hidden"</script>')
stream = (here/"stream.m3u8").read_text()
put("vod/ok.m3u8","application/vnd.apple.mpegurl",stream)
put("vod/miss.m3u8","application/vnd.apple.mpegurl",stream.replace("part1.ts","/part1.ts"))
for i in [0,1]:
    put(f"vod/part{i}.ts","video/mp2t",(here/f"part{i}.ts").read_bytes())
for version, start in [("old","./home"), ("new","/demo/home")]:
    put(f"demo/config/{version}.webmanifest","application/manifest+json",json.dumps({"name":"Basket","start_url":start,"scope":"/demo/","display":"standalone"}))
put("demo/home",html,"<h1>Basket 12</h1>")
for version, logo in [("old","../product/a.png"),("new",base+"/product/a.png")]:
    put(f"mail/{version}",html,f'<meta charset=utf-8><h1>Мастерская</h1><img alt="Курс 24" src="{logo}" width="80"><p>Курс 24 · аудитория 3</p>')
for version, left in [("old",0),("new",20)]:
    put(f"brand/{version}.svg","image/svg+xml",f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="40" viewBox="{left} 0 100 40"><rect x="20" y="0" width="100" height="40" fill="teal"/><circle cx="105" cy="20" r="10" fill="white"/></svg>')
put("desk.vcf","text/vcard; charset=utf-8","BEGIN:VCARD\r\nVERSION:4.0\r\nFN:Пункт 7\r\nORG:Студия;Приёмка\r\nNOTE:Склад\\, вход Б\\nПосле 10 часов\r\nEND:VCARD\r\n")
for v, amp in [("old","&"),("new","&amp;")]:
    put(f"{v}.xml",xml,f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{base}/find?tag=a%2Bb{amp}p=2</loc></url></urlset>')
put("find",txt,"result-2\n")
for i in (0,1):
    put(f"tiles/1/1/{i}.png","image/png",png(b"\xe2\x63\x24" if i==0 else b"\x1e\x8c\xcd"))
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def do_GET(self):
        path = urlsplit(self.path).path
        if path not in routes:
            return self.send_error(404)
        mime,body=routes[path]
        self.send_response(200)
        for k,v in [("Content-Type",mime),("Content-Length",str(len(body))),("Cache-Control","no-store"),("X-Content-Type-Options","nosniff"),("X-Robots-Tag","noindex")]:
            self.send_header(k,v)
        self.end_headers()
        if self.command=="GET":
            self.wfile.write(body)
        print(self.command,path,flush=True)
    do_HEAD=do_GET
with ThreadingHTTPServer(("127.0.0.1",18764),Handler) as server:
    print("http://127.0.0.1:18764/ready",flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
