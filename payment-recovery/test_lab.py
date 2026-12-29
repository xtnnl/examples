import os,copy,json,tempfile,unittest,threading,concurrent.futures as cf,http.client
from pathlib import Path
import lab
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        lab.DB=Path(self.tmp.name)/"test.db"
        lab.REFERENCE=Path(self.tmp.name)/"test.json"
        self.orig=json.loads(Path("provider.json").read_text())
        lab.REFERENCE.write_text(json.dumps(self.orig))
        lab.state()
        self.server=lab.ThreadingHTTPServer(("127.0.0.1",0),lab.Handler)
        self.server.strict=False
        self.t=threading.Thread(target=self.server.serve_forever,args=(.01,),daemon=True)
        self.t.start()
    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.t.join()
        self.tmp.cleanup()
    def post(self,path,body):
        c=http.client.HTTPConnection(*self.server.server_address,timeout=10)
        try:
            c.request("POST",path,body,{"Content-Type":"application/json"})
            r=c.getresponse()
            return r.status,r.read().strip()
        finally:c.close()
    def test_false_success(self):
        event=Path("event.json").read_bytes()
        self.assertEqual(self.post("/pay",event),(200,b"<html>Shop</html>"))
        self.server.strict=True
        from contextlib import redirect_stdout
        import io
        log = io.StringIO()
        with redirect_stdout(log):
            self.assertEqual(self.post("/pay",event)[0],404)
        self.assertEqual(log.getvalue().strip(), "POST 404 route not found")
        self.assertEqual(lab.state()["hits"],0)
        self.assertEqual(self.post(lab.ROUTE,Path("probe.json").read_bytes()),(200,b"probe: lab-72"))
        self.assertTrue(lab.reconcile().startswith("match"))
        self.assertEqual(lab.state()["grants"],0)
        self.assertEqual(lab.reconcile(True),"applied")
        self.assertEqual(self.post(lab.ROUTE,event),(200,b"already_applied"))
        self.assertEqual(lab.state()["grants"],1)
    def test_race(self):
        with cf.ThreadPoolExecutor(5) as pool:
            outcomes=list(pool.map(lambda i: lab.reconcile(True) if i%2 else self.post(lab.ROUTE,Path("event.json").read_bytes())[1].decode(),range(20)))
        self.assertEqual(outcomes.count("applied"),1)
        self.assertEqual(outcomes.count("already_applied"),19)
    def test_review(self):
        for path,value in [("status","waiting_for_capture"),("test",False),("id","another"),("paid",False),("amount.value","489.99"),("amount.currency","USD"),("metadata.order_id","1043"),("recipient.account_id","other"),("refunded_amount.value","1.00")]:
            p=copy.deepcopy(self.orig)
            *keys,k=path.split(".")
            dest=p
            for key in keys:dest=dest[key]
            dest[k]=value
            lab.REFERENCE.write_text(json.dumps(p))
            self.assertTrue(lab.reconcile(True).startswith("review"))
            self.assertEqual(lab.state()["grants"],0)
    def test_foreign(self):
        self.assertEqual(self.post(lab.ROUTE,Path("event.json").read_bytes().replace(b"1042",b"1043"))[0],400)
        self.assertEqual(lab.state()["hits"],0)
if __name__=="__main__": unittest.main()
