import unittest,json
from pathlib import Path
from unittest.mock import patch
from inspect_payment import read,inspect
class Guard(unittest.TestCase):
    def test_compare(self):
        pay=json.loads(Path("provider.json").read_text())
        pay["recipient"]["account_id"]="1234"
        def match():return inspect(pay,"1234","pay-1042","1042","490.00")
        self.assertTrue(match().startswith("match"))
        pay.pop("refunded_amount")
        self.assertTrue(match().startswith("review"))
        pay["test"]=False
        with self.assertRaises(ValueError):match()
    @patch("http.client.HTTPSConnection")
    def test_get_only(self,client):
        for key,pid in (("live_disabled","pay-1042"),("test_dummy","/anything")):
            with self.assertRaises(ValueError):read("1234",key,pid)
        client.assert_not_called()
        response=client.return_value.getresponse.return_value
        response.status=200
        response.read.return_value=b'{}'
        read("1234","test_dummy","pay-1042")
        self.assertEqual(client.return_value.request.call_args.args,("GET","/v3/payments/pay-1042"))
        self.assertEqual(client.call_args.args,("api.yookassa.ru",))
        response.status=302
        with self.assertRaises(ValueError):read("1234","test_dummy","pay-1042")
