import unittest,pathlib
class T(unittest.TestCase):
 def test_yaml(self):self.assertIn("readinessProbe",pathlib.Path("k8s/deployment.yaml").read_text())
