import unittest
from model_divergence_lab.core import compare
class T(unittest.TestCase):
 def test_pairs(self):
  r=compare({'a':'The result may be correct.','b':'The result is definitely correct.'})
  self.assertEqual(len(r['pairwise']),1); self.assertNotEqual(r['responses']['a']['certainty_index'],r['responses']['b']['certainty_index'])
if __name__=='__main__':unittest.main()
