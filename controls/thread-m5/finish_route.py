"""Import the reviewed router session, then fill ground planes and export native board."""
import pathlib,pcbnew as k
P=pathlib.Path(__file__).resolve().parent;H=P/'hardware'
b=k.LoadBoard(str(H/'M5.kicad_pcb'))
assert not list(b.Zones()), "Regenerate placement with build_hardware.py before importing routes"
assert k.ImportSpecctraSES(b,str(H/'M5.ses'))
for track in b.GetTracks():
 if type(track)==k.PCB_TRACK and track.GetWidth()<k.FromMM(.15):track.SetWidth(k.FromMM(.15))
# Router neck-down widening exposes a 9um clearance loss beside R18.
# Move the entire shared ENC_A_RAW vertex pair 25um right, preserving connectivity.
for track in b.GetTracks():
 if type(track)==k.PCB_TRACK and track.GetNetname()=='/ENC_A_RAW':
  for getter,setter in [(track.GetStart,track.SetStart),(track.GetEnd,track.SetEnd)]:
   q=getter()
   if abs(k.ToMM(q.x)-77.6909)<.0002 and 19<k.ToMM(q.y)<21:
    setter(k.VECTOR2I(q.x+k.FromMM(.025),q.y))
for fp in b.GetFootprints():
 for pad in fp.Pads():
  if (fp.GetReference(),pad.GetNumber()) in [('U4','4'),('U3','2'),('MCU1','13')]:pad.SetLocalZoneConnection(k.ZONE_CONNECTION_FULL)
# Continuous ground pours both sides. Their islands are removed by the zone filler.
for layer in [k.F_Cu,k.B_Cu]:
 z=k.ZONE(b);z.SetLayer(layer);z.SetNetCode(b.FindNet('/GND').GetNetCode());z.SetLocalClearance(k.FromMM(.25));z.SetThermalReliefGap(k.FromMM(.3));z.SetThermalReliefSpokeWidth(k.FromMM(.3));z.SetMinThickness(k.FromMM(.25))
 poly=z.Outline();poly.NewOutline()
 for x,y in [(1,1),(99,1),(99,54),(1,54)]:poly.Append(int(k.FromMM(x)),int(k.FromMM(y)))
 b.Add(z)
k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(H/'M5.kicad_pcb'),b)
print('Imported routes:',len(b.GetTracks()),'segments/vias; ground planes filled')
