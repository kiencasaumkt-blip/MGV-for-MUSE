"""Local regression cases. No generation, credentials or network."""
import unittest
import numpy as np
from delivery10 import trim_silence,contour,balance
from stage10 import compile_marks
from drama11 import jobs
class Direction(unittest.TestCase):
 def test_phrase(self):
  a=np.r_[np.full(9600,.12),np.zeros(14400),np.full(9600,.15)].astype(np.float32)
  b,log=trim_silence(a,dict(emotion='drive'))
  self.assertEqual(log,[[400,1000,130]])
  self.assertEqual(len(a)-len(b),470*24)
  self.assertTrue(np.array_equal(trim_silence(a,dict(breath_ms=[[640,790]]))[0],a))
  y=balance(contour(b,dict(emotion='slam')))
  self.assertTrue(len(y)==len(b) and abs(y).max()<.995)
 def test_anchor(self):
  x=dict(id='a',fish11=[[0,'urgent']],emotion='drive',stress='đúng',tts='Đọc đúng từng câu.',acting99='Nói như nhắc bạn.')
  import tempfile,contextlib
  with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
   _,a=jobs([x]);_,b=jobs([dict(x,take=2)])
   self.assertNotEqual(a,b)
   self.assertNotEqual(a,jobs([dict(x,fish11=[[0,'angry']])])[1])
   with self.assertRaises(ValueError):jobs([dict(x,fish11=[])])
 def test_direct(self):
  b=dict(subject='a',f=0,hit=4,move='push',join='portal',anchor=[540,890],signal=[130,880,540,890],arrival=34,accents10=[dict(kind='recoil',cue=34)])
  def run(**kw):return compile_marks(dict(frames=90,beats=[dict(b,**kw)]),int)
  self.assertEqual(run()['beats'][0]['marks10'][0]['frame'],34)
  with self.assertRaises(ValueError):run(arrival=29)
  with self.assertRaises(ValueError):run(signal=[],accents10=[])
  seq=[dict(b,join=k) for k in ['portal']+['match','sweep','portal']*3]
  with self.assertRaisesRegex(ValueError,'Repeating'):compile_marks(dict(frames=90,beats=seq),int)
if __name__=='__main__':unittest.main()
