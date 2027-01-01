#!/usr/bin/env python3
"""xTunnel API lab. 25 fixed examples. No credentials, real records or persistence.
Python 3.9+. Only public demonstration data. For short-lived local use.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs

class Handler(BaseHTTPRequestHandler):
    server_version = "XT-Example"
    sys_version = ""
    def setup(self):
        super().setup()
        self.connection.settimeout(4)
    def log_message(self, *_):
        pass
    def answer(self, status, value=None, mime="application/json", headers=None):
        body = b""
        if value is not None:
            if isinstance(value, bytes):
                body = value
            elif mime in ("application/json", "application/problem+json"):
                body = json.dumps(value, ensure_ascii=False).encode()
            else:
                body = value.encode()
        self.send_response(status)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Lab", "demo-25")
        if status not in (204,304):
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
        for k,v in (headers or {}).items():
            self.send_header(k,v)
        self.end_headers()
        if self.command != "HEAD" and body:
            self.wfile.write(body)
    def dispatch(self):
        ok=self.answer
        if self.headers.get("Transfer-Encoding"):
            return ok(400,{"error":"use Content-Length"})
        try:
            u=urlsplit(self.path)
            q=parse_qs(u.query,keep_blank_values=True,max_num_fields=16)
            size=int(self.headers.get("Content-Length",0))
        except ValueError:
            return ok(400)
        if size<0 or size>4096 or len(self.path)>1024:
            return ok(413)
        body=self.rfile.read(size)
        if len(body)!=size:
            return ok(400)
        key=(self.command,u.path)
        get=self.command=="GET"
        p=u.path
        h=self.headers
        if get and p=="/health":
            return ok(200,{"environment":"training","store":"demo-25"})
        if get and p=="/orders/42":
            return ok(200,"<html><title>Store</title></html>","text/html")
        if get and p=="/api/orders/42":
            return ok(200,{"id":"42","shop":"demo"})
        if get and p=="/report":
            role=h.get("X-Lab-Role")
            if role=="editor":return ok(200,{"rows":3})
            if role=="viewer":return ok(403,{"error":"reports.read"})
            return ok(401,{"error":"no demo role"},headers={"WWW-Authenticate":'Bearer realm="lab"'})
        if p=="/delivery/8":
            if get:return ok(200,{"state":"draft"})
            if self.command=="PUT":return ok(200,{"state":"preview"})
            return ok(405,headers={"Allow":"GET, PUT"})
        if key==("POST","/quote"):
            if h.get_content_type()!="application/json":
                return ok(415,{"expect":"application/json"})
            try:
                a=json.loads(body)
            except (ValueError,RecursionError):
                return ok(400,{"error":"bad json"})
            if a!={"sku":"A7"}:return ok(422,{"expect":"A7"})
            return ok(200,{"days":2})
        if key==("DELETE","/drafts/9"):return ok(204)
        if key==("POST","/exports"):return ok(202,{"task":"E7"},headers={"Location":"/jobs/E7"})
        if get and p=="/jobs/E7":
            return ok(200,{"state":"ready","url":"/files/E7.csv"})
        if get and p=="/products":
            if "after" not in q:return ok(200,{"ids":[41,42],"next":"b+2/="})
            if q["after"]==["b+2/="]:return ok(200,{"ids":[43],"next":None})
            return ok(400,{"error":"cursor"})
        if p=="/stock/A":
            if get:return ok(200,{"available":4},headers={"ETag":'"rev8"'})
            if self.command=="PUT":
                if h.get("If-Match")!='"rev8"':return ok(412,{"error":"check revision"})
                return ok(200,{"would_update":True})
        if get and p=="/quota":
            if q.get("attempt")==["2"]:return ok(200,{"remaining":2})
            return ok(429,{"error":"slow down"},headers={"Retry-After":"3"})
        if key==("POST","/note"):
            return ok(200 if size<=12 else 413,{"received":size,"limit":12})
        if key==("POST","/plain"):
            if h.get("Content-Encoding","identity").lower()!="identity":
                return ok(415,{"encodings":["identity"]})
            return ok(200,{"bytes":size})
        if get and p=="/search":
            return ok(200,{"filters":q})
        if get and p=="/receipt":
            n=9007199254740993
            return ok(200,{"as_number":n,"as_string":str(n)})
        if get and p=="/price":
            return ok(200,{"amount_minor":1250,"currency":"RUB","scale":2})
        if get and p=="/rates":
            if h.get("If-None-Match")=='"R9"':
                return ok(304,headers={"ETag":'"R9"'})
            return ok(200,{"delivery":180},headers={"ETag":'"R9"'})
        if get and p=="/files/E7.csv":
            return ok(200,'id,note\r\n7,"left, right"\r\n8,"line 1\r\nline 2"\r\n',
                      "text/csv; charset=utf-8",{"Content-Disposition":
                      "attachment; filename=report.csv; filename*=UTF-8''%D0%9E%D1%82%D1%87%D1%91%D1%82.csv"})
        if key==("POST","/address"):
            return ok(422,{"type":"about:blank","title":"Unprocessable Content","status":422,
                           "errors":[{"field":"city","code":"required"},{"field":"zip","code":"length"}]},
                      "application/problem+json")
        if key==("POST","/reserve"):
            k=h.get("Idempotency-Key","")
            if k!="test-42":return ok(400,{"error":"use demo key"})
            if q.get("state")==["empty"] and body==b"qty=1":return ok(201,{"reservation":"S8"})
            if q.get("state")==["saved"]:
                if body==b"qty=1":return ok(200,{"reservation":"S8","replayed":True})
                return ok(409,{"error":"key reused with a different payload"})
            return ok(400,{"error":"unknown fixture"})
        if get and p=="/batch":
            return ok(200,'{"id":7}\n{"id":}\n{"id":9}\n',"application/x-ndjson")
        if key==("POST","/graphql"):
            return ok(200,{"data":{"item":{"name":"A7","rating":None}},
                           "errors":[{"message":"ratings offline","path":["item","rating"]}]})
        if key==("POST","/soap"):
            return ok(500,'<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Body>'
                      '<s:Fault><faultcode>s:Client</faultcode><faultstring>SKU required</faultstring>'
                      '</s:Fault></s:Body></s:Envelope>',"text/xml; charset=utf-8")
        if get and p=="/catalog":
            accept=h.get("Accept","*/*")
            if accept=="application/vnd.demo.v2+json":return ok(200,b'{"items":["A7"]}',accept,{"Vary":"Accept"})
            if accept in ("*/*","application/json"):return ok(200,["A7"],headers={"Vary":"Accept"})
            return ok(406,{"error":"format"},headers={"Vary":"Accept"})
        if get and p=="/v1/items":return ok(200,{"version":1})
        return ok(404,{"error":"no demo route"})
    do_HEAD=do_GET=do_POST=do_PUT=do_DELETE=dispatch

if __name__=="__main__":
    with HTTPServer(("127.0.0.1",18790),Handler) as server:
        print("xTunnel API lab on http://127.0.0.1:18790  -  Ctrl+C to stop",flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
