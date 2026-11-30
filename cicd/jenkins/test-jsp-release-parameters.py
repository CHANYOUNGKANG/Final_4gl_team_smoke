"""Offline test of the actual Jenkins shell stage, with SSH stubbed; no live calls."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

JENKINSFILE = Path(__file__).with_name("Jenkinsfile.notice-jsp-release")
SHELL = re.search(r"sh '''(#!/bin/bash.*?)'''", JENKINSFILE.read_text(), re.S).group(1)

class ParameterTests(unittest.TestCase):
    def execute(self, **params):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "cicd/ansible").mkdir(parents=True)
            (root / "cicd/ansible/notice-jsp-release.py").write_text("# stub input\n")
            stub = root / "ssh"
            stub.write_text('#!/bin/bash\nprintf "MOCK SSH: %s\\n" "$*"\ncat >/dev/null\n')
            stub.chmod(0o700)
            env = {"PATH": str(root)+":"+os.environ["PATH"], "SMOKE_ANSIBLE_HOST":"test.invalid", **params}
            return subprocess.run(["bash","-c",SHELL],cwd=root,env=env,capture_output=True,text=True,timeout=10)
    def test_omitted_candidates(self):
        for mode in ("ROLLBACK_TEST","SWITCH"):
            r=self.execute(CONFIRM_TEST_TRAFFIC_CHANGE="true", RELEASE_MODE=mode)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertIn("python3 - "+mode,r.stdout)
    def test_explicit_empty(self):
        r=self.execute(CONFIRM_TEST_TRAFFIC_CHANGE="true", RELEASE_MODE="ROLLBACK_TEST", CANDIDATE_COMMIT="", CANDIDATE_TAG="", CANDIDATE_DIGEST="")
        self.assertEqual(r.returncode,0,r.stderr)
    def test_approval_required(self):
        for approval in ({},{"CONFIRM_TEST_TRAFFIC_CHANGE":"false"}):
            r=self.execute(RELEASE_MODE="ROLLBACK_TEST",**approval)
            self.assertNotEqual(r.returncode,0)
            self.assertNotIn("MOCK SSH",r.stdout)
    def test_missing_deploy_artifact_rejected(self):
        r=self.execute(CONFIRM_TEST_TRAFFIC_CHANGE="true",RELEASE_MODE="DEPLOY_SWITCH")
        self.assertNotEqual(r.returncode,0)
        self.assertNotIn("MOCK SSH",r.stdout)
    def test_unexpected_manual_artifact_rejected(self):
        r=self.execute(CONFIRM_TEST_TRAFFIC_CHANGE="true",RELEASE_MODE="ROLLBACK_TEST",CANDIDATE_COMMIT="x")
        self.assertNotEqual(r.returncode,0)
        self.assertNotIn("MOCK SSH",r.stdout)
if __name__=="__main__": unittest.main()
