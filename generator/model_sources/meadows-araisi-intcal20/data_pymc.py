# Meadows et al. (2023): eight retained paired measurements and IntCal20.
# This catalogue reconstruction interpolates the curve in continuous calendar year.
# Two pairs marked Outlier in the first supplementary model are excluded.
# Fetch source bytes only; never execute the authors' OxCal program.
from pathlib import Path
from urllib.request import Request,urlopen
import hashlib,io,json,re,zipfile
import xml.etree.ElementTree as ET
import numpy as np
def download(url,sha):
    req=Request(url,headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.cambridge.org/'})
    with urlopen(req,timeout=60) as response:data=response.read()
    if hashlib.sha256(data).hexdigest()!=sha:raise ValueError('Unrecognized source version')
    return data
supp=download('https://static.cambridge.org/content/id/urn:cambridge.org:id:article:S0033822223000243/resource/name/S0033822223000243sup001.docx','678519ee56504a302348d82d833de5a9cfe9f8c4c13a866ab08cef36c3243f47')
raw=download('https://intcal.org/curves/intcal20.14c','974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e')
tree=ET.fromstring(zipfile.ZipFile(io.BytesIO(supp)).read('word/document.xml'))
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
paras=[''.join(n.text or '' for n in para.findall('.//w:t',ns)) for para in tree.findall('.//w:p',ns)]
src='\n'.join(paras).split('Alternative wiggle-match model')[0]
records=[]
for match in re.finditer(r'R_Combine\("[^"]+\(([\d.]+)\)"\)\s*\{(.*?)\};',src,re.S):
    if 'Outlier' in match[2]:continue
    a=np.array([[float(x),float(y)] for x,y in re.findall(r'R_Date\("[^"]+",\s*(\d+),\s*(\d+)\)',match[2])])
    precision=1/a[:,1]**2
    records.append([float(match[1]),sum(a[:,0]*precision)/sum(precision),1/np.sqrt(sum(precision))])
assert len(records)==8
curve=np.loadtxt(io.BytesIO(raw),comments='#',delimiter=',')
curve=curve[np.argsort(curve[:,0])]
bp=np.arange(2040)
STAN_DATA={'D':1,'N':len(bp),'M':8,'gap':[v[0] for v in records],'r_mean':[v[1] for v in records],'r_sd':[v[2] for v in records],'cal_mu':np.interp(bp,curve[:,0],curve[:,1]).tolist(),'cal_sd':np.interp(bp,curve[:,0],curve[:,2]).tolist()}

DATA = STAN_DATA
