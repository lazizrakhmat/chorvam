"""Rebuild site from project sources: python3 tools/build.py <chorvam-ilova.html> <dizayn-v9-mobil.html> <repo dir>"""
import re,sys,subprocess,os
app,demo,out=sys.argv[1:4]
h=open(app).read()
h=re.sub(r'<link rel="apple-touch-icon" href="data:[^"]+">','<link rel="apple-touch-icon" href="apple-touch-icon.png">',h)
h=re.sub(r'<link rel="icon" href="data:[^"]+">','<link rel="icon" href="apple-touch-icon.png">',h)
h=re.sub(r'<link rel="manifest" href="data:[^"]+">','<link rel="manifest" href="manifest.json">',h)
tmp=out+'/.tmp_app.html';open(tmp,'w').write('<!doctype html>\n<html lang="uz">\n'+h.strip('\n')+'\n</html>\n')
subprocess.run([sys.executable,os.path.dirname(__file__)+'/app_patch.py',tmp,out+'/index.html'],check=True);os.remove(tmp)
d=open(demo).read();os.makedirs(out+'/demo',exist_ok=True)
open(out+'/demo/index.html','w').write('<!doctype html>\n<html lang="uz">\n'+d.strip('\n')+'\n</html>\n')
