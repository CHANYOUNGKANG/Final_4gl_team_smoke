#!/usr/bin/env python3
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
spec=importlib.util.spec_from_file_location("candidate",Path(__file__).with_name("notice-redis-candidate.py"))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Tests(unittest.TestCase):
    def setUp(self):
        self.old={"spec":{"template":{"spec":{"containers":[{"name":"notice","image":"old","env":[{"name":"GIT_COMMIT","value":"old"},{"name":"DB_NAME","value":"boarddb"},{"name":"REDIS_ENABLED","value":"true"}]}]}}}}
    def env(self,mode,host=""):
        t=m.template(self.old,"green","new","a"*40,mode,host)
        return {v["name"]:v for v in t["spec"]["containers"][0]["env"]}
    def test_baseline(self):
        e=self.env("baseline");self.assertEqual(e["REDIS_ENABLED"]["value"],"false");self.assertNotIn("REDIS_PASSWORD",e)
        self.assertEqual(e["DB_NAME"]["value"],"boarddb");self.assertEqual(self.old["spec"]["template"]["spec"]["containers"][0]["image"],"old")
    def test_enabled(self):
        e=self.env("enabled","master.smoke-redis.example.apn2.cache.amazonaws.com")
        self.assertEqual(e["REDIS_PASSWORD"]["valueFrom"]["secretKeyRef"]["name"],"smoke-redis-secret")
        self.assertNotIn("value",e["REDIS_PASSWORD"])
    def test_wrong_host(self):
        with self.assertRaises(ValueError):self.env("enabled","localhost")
    def test_fallback(self):
        self.assertEqual(self.env("fallback")["REDIS_HOST"]["value"],"smoke-cache-test.invalid")
    def test_hit_required(self):
        with patch.object(m,"probe_request",return_value=(200,"MISS",b"x"*200)):
            with self.assertRaises(ValueError):m.verify_page(1,"enabled")
    def test_fallback_verifies_body(self):
        with patch.object(m,"probe_request",return_value=(200,"FALLBACK",b'class="db-alert"'+b"x"*200)):
            with self.assertRaises(ValueError):m.verify_page(1,"fallback")
    def test_enabled_success(self):
        with patch.object(m,"probe_request",side_effect=[(200,"HIT",b"x"*200)]*4+[(200,"BYPASS",b"x"*200)]):
            m.verify_page(1,"enabled")
if __name__=="__main__":unittest.main()
