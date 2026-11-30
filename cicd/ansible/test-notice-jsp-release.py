import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
s=importlib.util.spec_from_file_location("release",Path(__file__).with_name("notice-jsp-release.py"))
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class Tests(unittest.TestCase):
    def actions(self):
        return [{"Type":"forward","ForwardConfig":{"TargetGroups":[{"TargetGroupArn":"b","Weight":0},{"TargetGroupArn":"g","Weight":100}]}}]
    def test_both_directions(self):
        groups={"blue":"b","green":"g"}
        a=self.actions()
        self.assertEqual(m.choose(a,groups),"green")
        b=m.switch_actions(a,groups,"blue")
        self.assertEqual(m.choose(b,groups),"blue")
        self.assertEqual(m.choose(a,groups),"green")
        self.assertEqual(m.canonical(m.switch_actions(b,groups,"green")),m.canonical(a))
    def test_mixed_stop(self):
        a=self.actions(); a[0]["ForwardConfig"]["TargetGroups"][0]["Weight"]=1
        with self.assertRaises(ValueError): m.choose(a,{"blue":"b","green":"g"})
    def test_stickiness_stop(self):
        a=self.actions(); a[0]["ForwardConfig"]["TargetGroupStickinessConfig"]={"Enabled":True}
        with self.assertRaises(ValueError): m.choose(a,{"blue":"b","green":"g"})
    def test_spread(self):
        for slot in m.SLOTS:
            d=m.spread(slot)[0]
            self.assertEqual(d["labelSelector"]["matchLabels"]["slot"],slot)
            self.assertEqual(d["topologyKey"],"topology.kubernetes.io/zone")
            self.assertEqual(d["minDomains"],1)
            self.assertEqual(d["whenUnsatisfiable"],"DoNotSchedule")
            self.assertEqual(d["nodeTaintsPolicy"],"Honor")
    def test_terminal_filter(self):
        def pod(phase,**md): return {"metadata":md,"status":{"phase":phase}}
        p=pod("Running")
        self.assertEqual(m.ready_pods([p,pod("Failed"),pod("Running",deletionTimestamp="now")]),[p])
    def test_health(self):
        h={"app":"haedeun-notice","status":"UP","db":"UP","storage":"UP","color":"blue","commit":"1234567"}
        self.assertTrue(m.health_identity(h,("blue","1234567")))
        h["db"]="DOWN"
        self.assertFalse(m.health_identity(h,("blue","1234567")))
if __name__=="__main__": unittest.main()
