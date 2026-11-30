"""Keep the paired surface/current movie beside the existing tracer comparison."""
from pathlib import Path
import hashlib,json,re,sys
SLUG='surface-velocity-comparison'
ROUTES=('experiments/langmuir-ak10-current2x','experiments/langmuir-ak20-current2x','previews/langmuir-ak20-current2x-first10')
START='<!-- surface-velocity:start -->';END='<!-- surface-velocity:end -->'
def apply(root):
 root=Path(root);base=root/'supplements'/SLUG;p=base/'manifest.json'
 if not p.exists():return 0
 r=json.loads(p.read_text());assert r['complete'] is True
 for name,digest in r['sha256'].items():
  assert name in ['surfaces_and_velocity'+x for x in ('.mp4','.png','.json','.verified.json')]
  f=base/name;assert f.is_file() and not f.is_symlink();assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 m=json.loads((base/'surfaces_and_velocity.json').read_text());v=json.loads((base/'surfaces_and_velocity.verified.json').read_text())
 assert m['render_complete'] and v['verified'] and v['all_frames_decoded']
 assert m['physical_interval_s']==[0.,30.] and m['physical_playback_speed']==.2 and m['cho_damping_multiplier']==2.4
 assert v['sha256']==r['sha256']['surfaces_and_velocity.mp4']
 assert m['current']['colors_clipped'] is False
 prefix='../../supplements/'+SLUG+'/'
 block=f'''{START}
<section id="surface-velocity-comparison">
<h2>Waves and along-wind currents · ak = 0.1 versus 0.2</h2>
<p>Four synchronized panels over 0–30 s: parent + Cho surfaces above and Lagrangian-mean x velocity below. ak = 0.1 is on the left; ak = 0.2 is on the right. Both use 2.4× Cho damping and play at 0.2× speed.</p>
<video style="max-height:none" controls playsinline preload="metadata" poster="{prefix}surfaces_and_velocity.png"><source src="{prefix}surfaces_and_velocity.mp4" type="video/mp4"></video>
<p>Red indicates flow in the positive x direction; blue indicates reverse flow. Both current panels share one fixed nonlinear color scale in cm/s throughout. It preserves the early velocity extremes while revealing weaker mixed currents later, without clipping or frame-by-frame rescaling. The full 12 cm water depth is shown, enlarged vertically 2×.</p>
<details><summary>Velocity definition and rendering</summary><p>Following the x-momentum visualization in <a href="https://doi.org/10.1017/jfm.2023.920">Wagner et al. (2023), figure 7(a)</a>, the lower panels show the wave-averaged Lagrangian-mean velocity u<sup>L</sup> on the top and two side faces. The mean current is retained. This is not the instantaneous orbital velocity or a velocity anomaly.</p><p>These are the existing saved current fields; no simulation was rerun. Adjacent staggered x faces are averaged to cell centers, and every saved spatial cell is displayed. Current snapshots are held between their 0.1 s outputs; the blue surfaces retain their 0.01 s cadence. The color mapping is asinh(u/5 cm s⁻¹), centered on zero with common fixed limits. Cho does not feed back into the current. Time is elapsed simulation time, starting from the pre-aged wind-drift state.</p></details>
<p><a href="{prefix}surfaces_and_velocity.mp4">Download the four-panel movie</a> · <a href="{prefix}surfaces_and_velocity.json">Rendering details</a></p>
</section>
{END}'''
 count=0
 for route in ROUTES:
  p=root/route/'index.html'
  if not p.exists():continue
  s=p.read_text();assert s.count(START)==s.count(END)<=1
  s=re.sub(re.escape(START)+'.*?'+re.escape(END)+'\n?','',s,flags=re.S)
  anchor='<!-- surface-tracer:end -->';i=s.find(anchor)
  if i>=0:
   i+=len(anchor)
   if s[i:i+1]=='\n':i+=1
  else:
   i=s.find('<!-- steepness-first10:start -->')
   if i<0:i=s.find('<section')
  assert i>=0
  p.write_text(s[:i]+block+'\n'+s[i:]);count+=1
 return count
if __name__=='__main__':print('Applied surface/velocity video to',apply(sys.argv[1] if len(sys.argv)>1 else 'gallery'),'pages')
