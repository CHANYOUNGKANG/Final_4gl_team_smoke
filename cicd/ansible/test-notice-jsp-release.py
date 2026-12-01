import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
s=importlib.util.spec_from_file_location("release",Path(__file__).with_name("notice-jsp-release.py"))
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class Tests(unittest.TestCase):
    def actions(self):
        return [{"Type":"forward","ForwardConfig":{"TargetGroups":[{"TargetGroupArn":"b","Weight":0},{"TargetGroupArn":"g","Weight":100}]}}]
    def listeners(self):
        return [{"Port":80,"Protocol":"HTTP","DefaultActions":[{"Type":"redirect",
                 "RedirectConfig":{"Protocol":"HTTPS","Port":"443","StatusCode":"HTTP_301",
                 "Host":"#{host}","Path":"/#{path}","Query":"#{query}"}}]},
                {"Port":443,"Protocol":"HTTPS","ListenerArn":"https","DefaultActions":self.actions()}]
    def test_https_listener_selection(self):
        self.assertEqual(m.select_https_listener(self.listeners())["ListenerArn"],"https")
        self.assertEqual(m.select_https_listener(list(reversed(self.listeners())))["ListenerArn"],"https")
    def test_reject_unsafe_listener(self):
        a=self.listeners()
        a[0]["DefaultActions"][0]["RedirectConfig"]["Port"]="80"
        with self.assertRaises(ValueError): m.select_https_listener(a)
        with self.assertRaises(ValueError): m.select_https_listener(self.listeners()[:1])
    def test_verified_https_transport(self):
        with patch.object(m.http.client,"HTTPSConnection") as c:
            m.request(m.PUBLIC_HOST,443,"/health")
            ctx=c.call_args.kwargs["context"]
            self.assertTrue(ctx.check_hostname)
            self.assertEqual(ctx.verify_mode,m.ssl.CERT_REQUIRED)
        with self.assertRaises(ValueError): m.request("other.example",443,"/health")
        with self.assertRaises(ValueError): m.request(m.PUBLIC_HOST,80,"/health")
        with patch.object(m.http.client,"HTTPConnection") as c:
            m.request("127.0.0.1",12345,"/health")
            c.assert_called_once_with("127.0.0.1",12345,timeout=5)
    def test_verify_no_release(self):
        from unittest.mock import Mock
        e=Mock()
        e.active="blue";e.candidate="green";e.host=m.PUBLIC_HOST
        e.slot.side_effect=[({},("blue","1234567")),({},("green","7654321"))]
        with patch.object(m,"Environment",return_value=e),patch.object(m,"check_http"),patch.object(m,"release") as release,patch.object(m.sys,"argv",["release","VERIFY"]):
            m.main()
            release.assert_not_called()
            e.modify.assert_not_called()
            e.update_candidate.assert_not_called()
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
    def test_synthetic_release_restores_original(self):
        from types import SimpleNamespace
        from unittest.mock import Mock
        e=SimpleNamespace(original=self.actions(),groups={"blue":"b","green":"g"},active="green",candidate="blue",host="fake")
        e.guard=Mock(); e.actions=Mock(return_value=m.switch_actions(e.original,e.groups,"blue"))
        e.modify=Mock(); e.confirm=Mock()
        a=("green","1234567"); c=("blue","7654321")
        sample=Mock()
        sample.rows=[("0","BASELINE","/health",200,*a,"PASS"),("1","CANDIDATE","/health",200,*c,"PASS"),("2","RESTORED","/health",200,*a,"PASS")]
        sample.finish.return_value=0
        with patch.object(m,"Samples",return_value=sample),patch.object(m,"backup"),patch.object(m.time,"sleep"):
            m.release(e,"ROLLBACK_TEST",a,c)
        self.assertEqual(e.modify.call_count,2)
        self.assertEqual(e.modify.call_args.args[0],e.original)
    def test_failed_route_rolls_back_and_fails(self):
        from types import SimpleNamespace
        from unittest.mock import Mock
        e=SimpleNamespace(original=self.actions(),groups={"blue":"b","green":"g"},active="green",candidate="blue",host="fake")
        e.guard=Mock(); e.actions=Mock(return_value=m.switch_actions(e.original,e.groups,"blue"))
        e.modify=Mock(); e.confirm=Mock(side_effect=[ValueError("candidate failed"),None])
        a=("green","1234567"); c=("blue","7654321")
        sample=Mock(); sample.rows=[("0","BASELINE","/health",200,*a,"PASS")]; sample.finish.return_value=0
        with patch.object(m,"Samples",return_value=sample),patch.object(m,"backup"),patch.object(m.time,"sleep"):
            with self.assertRaises(ValueError): m.release(e,"SWITCH",a,c)
        self.assertEqual(e.modify.call_args.args[0],e.original)
if __name__=="__main__": unittest.main()
