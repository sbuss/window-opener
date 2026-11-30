"""Exact overlap volume with independently checked cut fallback for OCC tangencies."""
FALLBACKS=[]
def common_volume(a,b):
 try:
  s=a.common(b)
  return 0. if s.isNull()else s.Volume
 except ValueError:
  try:
   s=a.common(b,1e-4);vol=0. if s.isNull()else s.Volume;FALLBACKS.append(dict(fuzzy_tolerance_mm=1e-4,volume_mm3=vol));return vol
  except ValueError:pass
  aa=a.cut(b);bb=b.cut(a)
  assert aa.isValid()and bb.isValid(),'Invalid fallback cut'
  x=a.Volume-(0 if aa.isNull()else aa.Volume);y=b.Volume-(0 if bb.isNull()else bb.Volume)
  assert abs(x-y)<.002 and min(x,y)>-.002,(x,y)
  FALLBACKS.append(dict(volume_from_both_cuts_mm3=[x,y]));return max(0.,x,y)
