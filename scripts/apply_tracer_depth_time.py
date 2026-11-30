"""Publish the horizontally averaged tracer diagnostic alongside paired movies."""
from pathlib import Path
import hashlib,json,re,sys
SLUG='tracer-depth-time'
ROUTES=('experiments/langmuir-ak10-current2x','experiments/langmuir-ak20-current2x','previews/langmuir-ak20-current2x-first10')
START='<!-- tracer-depth-time:start -->';END='<!-- tracer-depth-time:end -->'
FILES=['tracer_depth_time.png','tracer_depth_time.json','ak10_depth_time.csv','ak20_depth_time.csv','z99_comparison.csv','z99_overlay.png','z99_overlay.json']
def apply(root):
 root=Path(root);base=root/'supplements'/SLUG;p=base/'manifest.json'
 if not p.exists():return 0
 manifest=json.loads(p.read_text());assert manifest['complete']
 assert set(manifest['sha256'])==set(FILES)
 for name,digest in manifest['sha256'].items():
  f=base/name;assert f.is_file() and not f.is_symlink();assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 m=json.loads((base/'tracer_depth_time.json').read_text());assert m['complete'] and m['physical_interval_s']==[0,30]
 assert all(c['max_relative_inventory_error']<1e-9 and c['z99_integral_max_error']<1e-12 for c in m['cases'].values())
 overlay=json.loads((base/'z99_overlay.json').read_text());assert overlay['complete'] and overlay['source_csv_sha256']==manifest['sha256']['z99_comparison.csv']
 prefix='../../supplements/'+SLUG+'/'
 block=f'''{START}
<section id="tracer-depth-time">
<h2>Tracer concentration versus depth and time · ak = 0.1 and 0.2</h2>
<p>Following <a href="https://doi.org/10.1017/jfm.2023.920">Wagner et al. (2023), figure 8 and equation 3.14</a>, each panel shows horizontally averaged tracer concentration over the full 0–30 s interval. The cyan line is z<sub>99</sub>(t): the depth above which 99% of the tracer inventory resides.</p>
<a href="{prefix}tracer_depth_time.png"><img src="{prefix}tracer_depth_time.png" alt="Two depth-time diagrams of horizontally averaged tracer concentration for ak 0.1 and 0.2, with cyan 99 percent inventory-depth curves" style="width:100%;height:auto;max-height:none" loading="lazy"></a>
<p>The panels use identical normalization and a shared fixed nonlinear color scale, with no concentration clipping. At 30 s, z<sub>99</sub> is −11.78 cm for ak = 0.1 and −11.85 cm for ak = 0.2. Both approach the 12 cm tank bottom, so the late flattening of these curves should not be interpreted as a domain-independent saturation of mixing.</p>
<h3 id="z99-overlay">Direct comparison of tracer penetration</h3>
<a href="{prefix}z99_overlay.png"><img src="{prefix}z99_overlay.png" alt="Overlaid z99 time series: ak 0.1 solid blue and ak 0.2 dashed orange" style="width:100%;height:auto;max-height:none" loading="lazy"></a>
<p>The same z<sub>99</sub> curves are overlaid without concentration shading: solid blue for ak = 0.1, dashed orange for ak = 0.2. The largest additional penetration for ak = 0.2 is about 2.47 mm at t = 15.7 s. These are the existing saved tracer results, with the same tank-depth and numerical limitations described below.</p>
<p><a href="{prefix}z99_overlay.png">Download the comparison figure</a> · <a href="{prefix}z99_comparison.csv">Download both curves</a></p>
<details><summary>Calculation and limitations</summary><p>These are the horizontally averaged profiles from the same offline passive-tracer replay used in the movies: identical surface-cell release, diffusivity 10⁻⁷ m²/s, and transport by the saved Lagrangian-mean currents. No simulation was rerun. z<sub>99</sub> is calculated by integrating the finite-volume concentration with the actual nonuniform cell thicknesses and interpolating within the cell that crosses the 99% threshold. The plot uses the full saved spatial and temporal sampling.</p><p>The color transform is c/(c + c<sub>eq</sub>), normalized over c/c₀ from 0 to 1; c<sub>eq</sub> is the common initial inventory divided by tank depth. The label reports concentration, not transformed color values. This comparison is not a reproduction of the laboratory timing: t = 0 starts from the pre-aged wind-drift state. Saved-current cadence and numerical diffusion limit interpretation of the inferred mixing rates, and Cho does not feed back into the currents.</p></details>
<p><a href="{prefix}tracer_depth_time.png">Full-resolution figure</a> · <a href="{prefix}z99_comparison.csv">z₉₉ time series</a> · <a href="{prefix}ak10_depth_time.csv">ak = 0.1 profiles</a> · <a href="{prefix}ak20_depth_time.csv">ak = 0.2 profiles</a> · <a href="{prefix}tracer_depth_time.json">Method and checks</a></p>
</section>
{END}'''
 count=0
 for route in ROUTES:
  p=root/route/'index.html'
  if not p.exists():continue
  s=p.read_text();assert s.count(START)==s.count(END)<=1
  s=re.sub(re.escape(START)+'.*?'+re.escape(END)+'\n?','',s,flags=re.S)
  i=-1
  for anchor in ('<!-- surface-velocity:end -->','<!-- surface-tracer:end -->'):
   i=s.find(anchor)
   if i>=0:
    i+=len(anchor)
    if s[i:i+1]=='\n':i+=1
    break
  if i<0:i=s.find('<section')
  assert i>=0
  p.write_text(s[:i]+block+'\n'+s[i:]);count+=1
 return count
if __name__=='__main__':print('Applied tracer depth-time figure to',apply(sys.argv[1] if len(sys.argv)>1 else 'gallery'),'pages')
