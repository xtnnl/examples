"""Read one TEST payment from YooKassa. No payment creation or writes."""
import base64
from decimal import Decimal
import getpass
import http.client
import json
import re
import sys
import ssl

def inspect(p,shop,pid,order,total):
    if p.get("test") is not True:
        raise ValueError("not a test payment")
    if p.get("id") != pid or str(p["recipient"]["account_id"]) != shop:
        raise ValueError("payment or shop mismatch")
    if p.get("metadata",{}).get("order_id") != order:
        return "review: metadata.order_id"
    if p["amount"]["currency"]!="RUB" or Decimal(p["amount"]["value"])!=Decimal(total):
        return "review: amount or currency"
    if p["status"]!="succeeded" or p.get("paid") is not True:
        return "review: no final success"
    ref=p.get("refunded_amount")
    if not ref or ref.get("currency")!="RUB" or Decimal(ref["value"])!=0:
        return "review: check refunds separately"
    return "match: test, succeeded, paid, order, amount, zero refunded"

def read(shop,key,pid):
    if not re.fullmatch(r"[0-9]{1,20}",shop) or not re.fullmatch(r"test_[a-zA-Z0-9_-]+",key):
        raise ValueError("test credentials required")
    if not re.fullmatch(r"[a-zA-Z0-9-]{1,64}",pid):
        raise ValueError("invalid payment id")
    auth=base64.b64encode((shop+":"+key).encode()).decode()
    c=http.client.HTTPSConnection("api.yookassa.ru",timeout=12,context=ssl.create_default_context())
    try:
        c.request("GET","/v3/payments/"+pid,headers={"Authorization":"Basic "+auth})
        r=c.getresponse()
        if r.status!=200:
            raise ValueError("HTTP "+str(r.status))
        return json.loads(r.read(256000))
    finally:
        c.close()

if __name__=="__main__":
    if not sys.stdin.isatty():
        sys.exit("Run this in a private terminal.")
    shop=input("Test shopId: ").strip()
    pid=input("Stored payment_id: ").strip()
    order=input("Expected metadata.order_id: ").strip()
    total=input("Expected amount in RUB (e.g. 490.00): ").strip()
    if not order or not re.fullmatch(r"[0-9]+[.][0-9]{2}",total) or Decimal(total)<=0:
        sys.exit("Check order and amount.")
    try:
        key=getpass.getpass("Test secret (test_...): ").strip()
        print(inspect(read(shop,key,pid),shop,pid,order,total))
    except Exception as e:
        sys.exit("No verdict. Check network, credentials and payment details. "+type(e).__name__)
