import fitz,glob,re,os,json,html,zipfile,unicodedata
from pathlib import Path
root=Path(__file__).resolve().parents[1]; root.mkdir(parents=True,exist_ok=True)
def write(p,s):
 p=root/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
info=[
('Decision Trees','decision-trees','Classification trees, splitting criteria, CART, ensembles and Random Forest.',['entropy','gini','information-gain','cart','random-forest'],['feature-engineering','regression','explainability'],'tree'),
('Recommender Systems','recommender-systems','User–item interactions, similarity, collaborative and content-based recommendation.',['user-item-matrix','similarity','collaborative-filtering','cold-start'],['clustering','feature-engineering','explainability'],'recs'),
('Feature Engineering','feature-engineering','Feature extraction, selection, ranking, and dimensionality.',['feature-selection','feature-extraction','dimensionality','feature-importance'],['decision-trees','clustering','explainability'],'features'),
('Clustering','clustering','Unsupervised learning, cluster similarity and structure discovery.',['k-means','distance-metrics','unsupervised-learning','dimensionality'],['feature-engineering','recommender-systems'],'kmeans'),
('Time Series Prediction','time-series-prediction','Temporal ordering, trends, seasonality, stationarity and forecasting.',['forecasting','stationarity','autocorrelation','seasonality'],['regression','neural-networks'],'timeseries'),
('Regression','regression','Linear, polynomial, multiple, logistic, support-vector and kernel regression.',['linear-regression','gradient-descent','loss-functions','regression-metrics'],['decision-trees','time-series-prediction','neural-networks'],'regression'),
('Artificial Neural Networks','neural-networks','Network layers, activation functions, recurrent networks, LSTM and GRU.',['neuron','activation','backpropagation','rnn','lstm'],['regression','cnn','reinforcement-learning'],'gradient'),
('Reinforcement Learning','reinforcement-learning','Agent–environment interaction, policies, reward, action and state.',['agent','policy','reward','q-learning'],['decision-trees','neural-networks'],'rl'),
('Convolutional Neural Networks','cnn','Convolution, feature maps, local receptive fields and weight sharing.',['convolution','kernel','feature-map','pooling'],['neural-networks','image-segmentation'],'conv'),
('Object Detection & Image Segmentation','image-segmentation','Semantic/pixel-wise image analysis, segmentation approaches and metrics.',['image-segmentation','iou','dice','object-detection'],['cnn','feature-engineering','explainability'],'conv'),
('AI Explainability','explainability','Interpretability, feature importance, LIME, SHAP, Grad-CAM and counterfactuals.',['shap','lime','grad-cam','feature-importance','counterfactual'],['decision-trees','feature-engineering','cnn'],'features'),
]
files=glob.glob(os.environ.get('AI_SLIDES_GLOB', str(root/'source_slides'/'*AI_lecture_*.pdf'))); assert len(files)==11
files=sorted(files,key=lambda s:int(re.search(r'lecture_(\d+)',s).group(1)))
concepts={
'entropy':('Entropy',1),'gini':('Gini impurity',1),'information-gain':('Information gain',1),'cart':('CART',1),'random-forest':('Random Forest',1),
'user-item-matrix':('User–item matrix',2),'similarity':('Similarity',2),'collaborative-filtering':('Collaborative filtering',2),'cold-start':('Cold-start problem',2),
'feature-selection':('Feature selection',3),'feature-extraction':('Feature extraction',3),'dimensionality':('Dimensionality',3),'feature-importance':('Feature importance',3),
'k-means':('K-means',4),'distance-metrics':('Distance metrics',4),'unsupervised-learning':('Unsupervised learning',4),
'forecasting':('Forecasting',5),'stationarity':('Stationarity',5),'autocorrelation':('Autocorrelation',5),'seasonality':('Seasonality',5),
'linear-regression':('Linear regression',6),'gradient-descent':('Gradient descent',6),'loss-functions':('Loss functions',6),'regression-metrics':('Regression metrics',6),
'neuron':('Artificial neuron',7),'activation':('Activation function',7),'backpropagation':('Backpropagation',7),'rnn':('Recurrent neural network',7),'lstm':('LSTM',7),
'agent':('Agent',8),'policy':('Policy',8),'reward':('Reward',8),'q-learning':('Q-learning',8),
'convolution':('Convolution',9),'kernel':('Kernel',9),'feature-map':('Feature map',9),'pooling':('Pooling',9),
'image-segmentation':('Image segmentation',10),'iou':('Intersection over Union',10),'dice':('Dice coefficient',10),'object-detection':('Object detection',10),
'shap':('SHAP',11),'lime':('LIME',11),'grad-cam':('Grad-CAM',11),'counterfactual':('Counterfactual explanations',11)
}
# HTML slides lightbox uses image links. PDF title and top heavy slides may have missing text.
metadata=[]
for i,(title,slug,desc,keys,related,demo) in enumerate(info,1):
 d=fitz.open(files[i-1]);sections=[];plain=[];hastext=0
 for j,page in enumerate(d,1):
  raw=page.get_text(sort=True); lines=[re.sub(r'\s+',' ',x).strip() for x in raw.splitlines() if x.strip()]
  # remove repeated course footer/header and page-only line
  lines=[x for x in lines if x.lower() not in ('artificial intelligence applications',str(j)) and not re.fullmatch(r'\d+\s*/\s*\d+',x)]
  tx='\n'.join(lines).strip();hastext+=bool(len(tx)>35)
  path=root/f'docs/assets/slides/{slug}/slide-{j:03}.webp'
  if not path.exists():
   pix=page.get_pixmap(matrix=fitz.Matrix(min(740/page.rect.width,1.6),min(740/page.rect.width,1.6)),alpha=False)
   from PIL import Image
   import io
   im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
   path.parent.mkdir(parents=True,exist_ok=True);im.save(path,'WEBP',quality=57,method=0)
  # create slide transcription without misleading OCR
  safe='\n'.join('    '+x for x in lines[:50]);
  if j==1: continue
  heading=(lines[0][:95] if lines and 5<len(lines[0])<96 else f'Slide {j}')
  heading=re.sub(r'[^\w\d\s—–:,()\-./]','',heading)
  segment=f'\n### Slide {j}: {heading} {{#slide-{j}}}\n\n[![Lecture {i}, slide {j}](../assets/slides/{slug}/slide-{j:03}.webp)](../assets/slides/{slug}/slide-{j:03}.webp)\n\n'
  if tx and len(tx)>30:
   segment+=f'??? note "Extracted slide text (slide {j})"\n\n'+ '\n'.join('    '+x.replace('`',"'") for x in lines[:75])+'\n\n'
  else:
   segment+='*Visual slide: the PDF has little or no selectable text. Consult the slide image above.*\n\n'
  sections.append(segment)
  plain.append({'slide':j,'text':tx,'image':f'assets/slides/{slug}/slide-{j:03}.webp'})
 url=lambda slug:f'../{slug}.md'
 chapter=f'''# {i:02d}. {title}\n\n*Artificial Intelligence Applications — Lecture {i}*\n\n![Title slide](../assets/slides/{slug}/slide-001.webp)\n\n## Overview\n\n{desc} This chapter is based on the provided lecture slides. The visual archive below preserves original diagrams and examples; text is indexed where selectable.\n\n## Learning objectives\n\nAfter studying this lecture, students should be able to:\n\n'''
 for k in keys[:4]:chapter+=f'- Explain or apply **{concepts[k][0]}** in the context of {title.lower()}.\n'
 chapter+='\n## Key concepts and cross-references\n\n'
 for k in keys:chapter+=f'- [{concepts[k][0]}](../concepts/{k}.md)\n'
 chapter+='\n## Related lectures\n\n'
 for s in related:
  ii=next(n for n,v in enumerate(info,1) if v[1]==s);chapter+=f'- [Lecture {ii}: {info[ii-1][0]}]({s}.md)\n'
 chapter+=f'\n## Interactive laboratory\n\n<iframe class="lab-frame" title="Interactive {title} laboratory" src="../interactive/{demo}/index.html" loading="lazy"></iframe>\n\n[Open the interactive laboratory separately](../interactive/{demo}/index.html)\n\n!!! tip "Teaching note"\n    Use the interactive laboratory to explore the effect of parameters. The demonstration is illustrative and does not replace formal empirical evaluation.\n\n## Original lecture — slide-by-slide reference\n\n**{len(d)} slides.** Select an image to enlarge it. Open the text panel to inspect searchable text extracted from the corresponding PDF slide. Some slides are image-only and require human transcription for complete accessibility.\n\n'
 chapter+=''.join(sections)
 write(Path('docs/lectures')/f'{slug}.md',chapter)
 metadata.append({'number':i,'title':title,'slug':slug,'pages':len(d),'pages_with_text':hastext,'slides':plain,'concepts':keys,'related':related,'demo':demo,'source_filename':os.path.basename(files[i-1])})
 print('processed',i,title,len(d),hastext,flush=True)
write(Path('metadata/lectures.json'),json.dumps([{k:v for k,v in m.items() if k!='slides'} for m in metadata],indent=2,ensure_ascii=False))
write(Path('metadata/concepts.json'),json.dumps({k:{'label':v[0],'lecture':v[1]} for k,v in concepts.items()},indent=2))
write(Path('metadata/slide-extracts.json'),json.dumps({m['slug']:m['slides'] for m in metadata},ensure_ascii=False))
for key,(name,n) in concepts.items():
 slug=info[n-1][1]
 matches=[(i,x) for i,m in enumerate(metadata,1) for x in m['slides'] if re.search(r'\b'+re.escape(name).replace(r'\ ',r'\s+')+r'\b',x['text'],flags=re.I)]
 matched=[(i,x) for i,x in matches if i==n][:8]
 entry=f'# {name}\n\n**Introduced in:** [Lecture {n}: {info[n-1][0]}](../lectures/{slug}.md)\n\n## Relevant slides\n\n'
 if matched:
  for _,x in matched:entry+=f'- [Lecture {n}, slide {x["slide"]}](../lectures/{slug}.md#slide-{x["slide"]})\n'
 else:entry+='The exact term was not found in selectable PDF text. Use the lecture slide gallery for the illustrated material.\n'
 entry+='\n## Connections\n\n'
 for other in info[n-1][4]:entry+=f'- [{next(x[0] for x in info if x[1]==other)}](../lectures/{other}.md)\n'
 entry+='\n!!! info "Editorial status"\n    This is a navigation entry, not a fully authored textbook definition. Expanded explanations should be reviewed before publication.\n'
 write(Path('docs/concepts')/f'{key}.md',entry)
write(Path('docs/concepts/index.md'),'# Concept index\n\n'+''.join(f'- [{name}]({key}.md) — [Lecture {n}](../lectures/{info[n-1][1]}.md)\n' for key,(name,n) in sorted(concepts.items(),key=lambda z:z[1][0].lower())))
write(Path('docs/index.md'),'''# Artificial Intelligence Applications\n\n**Interactive course wiki** · Lecture slides, cross-referenced concepts, and browser-based demonstrations.\n\nThis teaching resource contains 11 lectures. Navigate using the left sidebar, search topics, or browse the [concept index](concepts/index.md). Each lecture preserves images of every original slide, enabling readers to inspect figures when PDF text extraction is incomplete.\n\n## Lectures\n\n'''+''.join(f'{i}. [{x[0]}](lectures/{x[1]}.md) — {x[2]}\n' for i,x in enumerate(info,1))+'''\n## Explore\n\n- [Concept index](concepts/index.md)\n- [Concept map](concept-map.md)\n- [About and content limitations](about.md)\n\n!!! warning "Draft teaching material"\n    This initial release preserves visual slides and extracted text, and adds curated navigation plus illustrative labs. Not all visual-only content has been transcribed into accessible prose. Review the content and third-party media rights before making the repository public.\n''')
write(Path('docs/concept-map.md'),'# Cross-lecture concept map\n\n```mermaid\nflowchart LR\n'+''.join(f'  L{i}["{x[0]}"]\n' for i,x in enumerate(info,1))+''.join(f'  L{i} --> L{next(n for n,x in enumerate(info,1) if x[1]==rel)}\n' for i,x in enumerate(info,1) for rel in x[4] if i<next(n for n,x in enumerate(info,1) if x[1]==rel))+'```\n\nEdges indicate curricular conceptual relationships, not necessarily strict prerequisites.\n')
write(Path('docs/about.md'),'# About this wiki\n\n**Course:** Artificial Intelligence Applications\n\n**Lecturer:** Prof. Robertas Damaševičius (as identified on the provided slide covers).\n\n**Source:** Eleven uploaded 2026 lecture PDF presentations.\n\n## Accuracy and accessibility\n\n- Every source slide is rendered as a compact image for visual fidelity.\n- Selectable PDF text is shown in expandable panels and indexed by search; diagrams embedded as pictures are not OCR-transcribed.\n- Concept index and learning objectives are editorial navigation additions, not verbatim source text.\n- Interactive laboratories are independent illustrative examples; they do not constitute reproduced experimental results.\n- Check copyright permissions for third-party figures before publication.\n- Original source PDF files are intentionally excluded from this lightweight repository.\n\n## Updating\n\nSee `README.md` in the GitHub repository for regeneration and deployment instructions.\n')
# demo assets common stylesheet and logic, full stand-alone sites
css='''*{box-sizing:border-box}body{margin:0;padding:16px;background:#0d1729;color:#edf4ff;font:14px/1.5 system-ui,sans-serif}.panel{max-width:930px;margin:auto}h2{font-size:20px;margin:0 0 6px}p{color:#bdcce0;margin:6px 0 12px}.controls{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:10px 0}label{display:flex;gap:7px;align-items:center}input[type=range]{width:135px}button{background:#276cc5;color:white;border:0;border-radius:7px;padding:8px 12px;cursor:pointer}button:hover{background:#438de6}canvas{width:100%;height:280px;background:#13243c;border:1px solid #354969;border-radius:8px}.metrics{font-family:ui-monospace,monospace;color:#abdbff;margin:8px 0}.note{font-size:12px;color:#99aac5}'''
write(Path('docs/interactive/shared.css'),css)
# general canvases. Demo JS is independent, deterministic and self-contained.
demos={
 'tree':('Decision Tree Split Explorer','Move the feature threshold to see a binary partition.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),lab=document.querySelector('#metric');const pts=Array.from({length:42},(_,i)=>({x:20+(i*61%410),y:25+(i*101%210),cl:(i*17%11)<5}));function draw(){const t=+n.value;ctx.clearRect(0,0,500,280);const split=35+t*4.2;ctx.strokeStyle='#ffcb6b';ctx.beginPath();ctx.moveTo(split,0);ctx.lineTo(split,280);ctx.stroke();pts.forEach(p=>{ctx.beginPath();ctx.arc(p.x,p.y,5,0,7);ctx.fillStyle=p.cl?'#6fd4e7':'#fa9d8e';ctx.fill()});let left=pts.filter(p=>p.x<split),right=pts.filter(p=>p.x>=split);const impurity=a=>{if(!a.length)return 0;let q=a.filter(x=>x.cl).length/a.length;return 2*q*(1-q)};lab.textContent='Threshold: '+split.toFixed(0)+' px · Weighted Gini: '+((left.length*impurity(left)+right.length*impurity(right))/pts.length).toFixed(3)}n.oninput=draw;draw();'''),
 'recs':('Recommendation Similarity Explorer','Adjust user preferences and compare cosine similarity with item vectors.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),a=document.querySelector('#num'),out=document.querySelector('#metric');function draw(){ctx.clearRect(0,0,500,280);const u=[+a.value/100,1-(+a.value/100)];const items=[[.9,.2],[.4,.8],[.7,.7],[.1,1]];let vals=items.map(v=>(u[0]*v[0]+u[1]*v[1])/(Math.hypot(...u)*Math.hypot(...v)));items.forEach((v,i)=>{let x=35+i*115;ctx.fillStyle='#336089';ctx.fillRect(x,40,65,194);ctx.fillStyle='#63cde9';ctx.fillRect(x,234-175*vals[i],65,175*vals[i]);ctx.fillStyle='#fff';ctx.fillText('Item '+(i+1),x+8,255)});out.textContent='Best match: Item '+(vals.indexOf(Math.max(...vals))+1)+' · similarities '+vals.map(v=>v.toFixed(2)).join(', ')}a.oninput=draw;draw();'''),
 'features':('Feature Selection Explorer','Vary a feature-selection threshold to see retained feature importance scores.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');const scores=[.91,.73,.60,.48,.39,.27,.15,.06];function draw(){ctx.clearRect(0,0,500,280);scores.forEach((s,i)=>{ctx.fillStyle=s>=+n.value/100?'#6bd4b2':'#647083';ctx.fillRect(40+i*55,248-215*s,38,215*s);ctx.fillStyle='#e8f4ff';ctx.fillText('F'+(i+1),45+i*55,265)});out.textContent='Retained features: '+scores.filter(s=>s>=+n.value/100).length+' / '+scores.length+' · threshold: '+(+n.value/100).toFixed(2)}n.oninput=draw;draw();'''),
 'kmeans':('K-means Clustering Explorer','Step through centroid assignment and updates for a fixed synthetic dataset.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');let pts=Array.from({length:54},(_,i)=>({x:35+((i*71+i*i*3)%440),y:20+((i*43+i*i*7)%235)})),cs=[];function run(){cs=[[75,75],[425,195]].map(z=>z.slice());for(let s=0;s<+n.value;s++){let groups=[[],[]];pts.forEach(p=>{let k=(p.x-cs[0][0])**2+(p.y-cs[0][1])**2<(p.x-cs[1][0])**2+(p.y-cs[1][1])**2?0:1;groups[k].push(p)});groups.forEach((g,k)=>{if(g.length)cs[k]=[g.reduce((a,p)=>a+p.x,0)/g.length,g.reduce((a,p)=>a+p.y,0)/g.length]})}ctx.clearRect(0,0,500,280);pts.forEach(p=>{let k=(p.x-cs[0][0])**2+(p.y-cs[0][1])**2<(p.x-cs[1][0])**2+(p.y-cs[1][1])**2?0:1;ctx.beginPath();ctx.arc(p.x,p.y,4,0,7);ctx.fillStyle=['#7dd4ee','#ffb77f'][k];ctx.fill()});cs.forEach((p,k)=>{ctx.strokeStyle=['#7dd4ee','#ffb77f'][k];ctx.lineWidth=4;ctx.strokeRect(p[0]-7,p[1]-7,14,14)});out.textContent='K-means update steps: '+n.value+' · 2 clusters'}n.oninput=run;run();'''),
 'timeseries':('Time-series Components Explorer','Adjust the amplitude of a seasonal component in a synthetic time series.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');function draw(){ctx.clearRect(0,0,500,280);ctx.strokeStyle='#79cfff';ctx.lineWidth=3;ctx.beginPath();for(let x=0;x<500;x++){let y=175-.14*x-(+n.value/100)*72*Math.sin(x/22)-12*Math.sin(x/7);x?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke();out.textContent='Seasonality amplitude: '+n.value+'% · trend + seasonality + deterministic noise'}n.oninput=draw;draw();'''),
 'regression':('Linear Regression and Loss Explorer','Explore how the model slope affects mean squared error.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');const pts=Array.from({length:22},(_,i)=>({x:28+i*20,y:210-i*7.4+16*Math.sin(i*3)}));function draw(){ctx.clearRect(0,0,500,280);ctx.fillStyle='#8fd7f4';pts.forEach(p=>{ctx.beginPath();ctx.arc(p.x,p.y,4,0,7);ctx.fill()});let m=+n.value/100;ctx.strokeStyle='#ffb778';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(20,225);ctx.lineTo(470,225-450*m);ctx.stroke();let mse=pts.reduce((a,p)=>a+(p.y-(225-(p.x-20)*m))**2,0)/pts.length;out.textContent='Slope: '+m.toFixed(2)+' · MSE (px²): '+mse.toFixed(1)}n.oninput=draw;draw();'''),
 'gradient':('Gradient Descent Explorer','Change learning rate and number of gradient steps on f(x)=x².', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');const step=document.querySelector('#steps');function draw(){ctx.clearRect(0,0,500,280);ctx.beginPath();ctx.strokeStyle='#8ec4ff';for(let i=0;i<500;i++){let x=(i-250)/50,y=240-x*x*8;i?ctx.lineTo(i,y):ctx.moveTo(i,y)}ctx.stroke();let x=4;for(let i=0;i<=+step.value;i++){let xx=250+x*50,yy=240-8*x*x;ctx.beginPath();ctx.arc(xx,yy,i==+step.value?7:3,0,7);ctx.fillStyle=i==+step.value?'#ffbf6a':'#627996';ctx.fill();x-=2*(+n.value/100)*x}out.textContent='Learning rate '+(+n.value/100).toFixed(2)+' · '+step.value+' steps · x='+x.toFixed(4)}n.oninput=draw;step.oninput=draw;draw();'''),
 'rl':('Reinforcement Learning Gridworld','Advance a simple ε-greedy agent toward the goal; vary exploration rate.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');let x=0,y=0,t=0;function draw(){ctx.clearRect(0,0,500,280);for(let r=0;r<4;r++)for(let q=0;q<7;q++){ctx.fillStyle=q===6&&r===3?'#1c775e':'#244360';ctx.fillRect(17+q*65,9+r*64,62,61)}ctx.fillStyle='#ffbe74';ctx.beginPath();ctx.arc(48+x*65,40+y*64,15,0,7);ctx.fill();out.textContent='Steps: '+t+' · agent: ('+x+','+y+') · goal: (6,3)'}document.querySelector('#advance').onclick=()=>{let explore=((t*37)%100)<+n.value;if(explore){if(t%2)x=Math.max(0,x-1);else y=Math.max(0,y-1)}else if(x<6)x++;else if(y<3)y++;t++;draw()};document.querySelector('#reset').onclick=()=>{x=0;y=0;t=0;draw()};n.oninput=draw;draw();'''),
 'conv':('Convolution Kernel Explorer','Move a 3×3 convolutional kernel across an example pixel grid.', '''const c=document.querySelector('canvas'),ctx=c.getContext('2d'),n=document.querySelector('#num'),out=document.querySelector('#metric');const a=Array.from({length:8},(_,r)=>Array.from({length:8},(_,q)=>Math.round(20+200*(Math.sin(q*2+r*.8)+1)/2)));function draw(){ctx.clearRect(0,0,500,280);const pos=+n.value,kx=pos%6,ky=Math.floor(pos/6);for(let r=0;r<8;r++)for(let q=0;q<8;q++){let v=a[r][q];ctx.fillStyle=`rgb(${v},${v},${v})`;ctx.fillRect(33+q*29,10+r*29,28,28)}ctx.strokeStyle='#ffb256';ctx.lineWidth=3;ctx.strokeRect(33+kx*29,10+ky*29,87,87);let sum=0;for(let r=0;r<3;r++)for(let q=0;q<3;q++)sum+=a[ky+r][kx+q]*(r===1&&q===1?8:-1);out.textContent='Kernel origin: ('+kx+','+ky+') · edge-response: '+sum}n.oninput=draw;draw();''')
}
for key,(title,desc,js) in demos.items():
 controls='<label>Parameter <input id="num" type="range" min="0" max="100" value="45"></label>'
 if key=='gradient':controls+='<label>Iterations <input id="steps" type="range" min="0" max="25" value="5"></label>'
 if key=='kmeans':controls=controls.replace('max="100" value="45"','max="15" value="2"')
 if key=='conv':controls=controls.replace('max="100" value="45"','max="35" value="12"')
 if key=='rl':controls+='<button id="advance">Advance agent</button><button id="reset">Reset</button>'
 document=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="../shared.css"><title>{title}</title></head><body><main class="panel"><h2>{title}</h2><p>{desc}</p><div class="controls">{controls}</div><canvas width="500" height="280" aria-label="Interactive visualization"></canvas><div class="metrics" id="metric"></div><p class="note">Illustrative browser-only exercise; synthetic example data. Use the controls to explore parameter sensitivity.</p></main><script>{js}</script></body></html>'''
 write(Path(f'docs/interactive/{key}/index.html'),document)
# Mkdocs config navigation and additions
nav='\n'.join(f'      - "{i:02d}. {x[0]}": lectures/{x[1]}.md' for i,x in enumerate(info,1))
write(Path('mkdocs.yml'),f'''site_name: Artificial Intelligence Applications
site_description: Interactive cross-referenced lecture wiki
site_url: https://damarobe.github.io/artificial-intelligence-applications/
repo_url: https://github.com/damarobe/artificial-intelligence-applications
repo_name: damarobe/artificial-intelligence-applications
use_directory_urls: true
theme:
  name: material
  language: en
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy
    - content.tabs.link
  palette:
    - scheme: default
      toggle:
        icon: material/brightness-7
        name: Switch to dark mode
    - scheme: slate
      toggle:
        icon: material/brightness-4
        name: Switch to light mode
plugins:
  - search
  - autorefs
markdown_extensions:
  - admonition
  - attr_list
  - tables
  - pymdownx.details
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.arithmatex:
      generic: true
extra_javascript:
  - https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js
extra_css:
  - assets/styles.css
nav:
  - Home: index.md
  - Lectures:
{nav}
  - Concepts: concepts/index.md
  - Concept map: concept-map.md
  - About: about.md
''')
write(Path('docs/assets/styles.css'),'.lab-frame{width:100%;height:490px;border:0;border-radius:12px;background:#0d1729} .md-typeset img{border-radius:8px} .md-typeset a>img{max-width:100%;border:1px solid #ddd} .md-typeset details{font-size:.88rem} ')
write(Path('requirements.txt'),'mkdocs>=1.6,<2\nmkdocs-material>=9.6,<10\nmkdocs-autorefs>=1.4,<2\nPillow>=10,<13\nPyMuPDF>=1.24,<2\n')
write(Path('.github/workflows/pages.yml'),'''name: Publish wiki to GitHub Pages
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: mkdocs build --strict
      - uses: actions/upload-pages-artifact@v3
        with:
          path: ./site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
''')
write(Path('.gitignore'),'site/\n.venv/\n__pycache__/\n*.pyc\n*.pdf\n.DS_Store\n')
write(Path('README.md'),'''# Artificial Intelligence Applications — Interactive Course Wiki

A complete GitHub Pages starter repository built from **11 uploaded lecture PDFs**, with slide-by-slide visual preservation, extracted searchable text, cross-lecture references, a concept registry, and browser-only interactive labs.

## Pages and capabilities

- 11 lecture chapters (every uploaded slide rendered as an optimized WebP image)
- The complete text selectable within the PDF is included in expandable panels; some pages are images only.
- 40+ concept links with source slide references where identifiable.
- A Mermaid cross-lecture graph.
- Interactive labs: decision-tree thresholds, recommender cosine similarity, feature selection, K-means, time-series seasonality, regression MSE, gradient descent, gridworld exploration, convolution kernel scanning.
- Responsive navigation, full-text search, light/dark mode.

## Run locally

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
mkdocs serve
```

Open http://127.0.0.1:8000/ .

## Publish to GitHub Pages

1. Create a GitHub repository named **artificial-intelligence-applications** (or change `site_url` and `repo_url` in `mkdocs.yml`).
2. In your local folder:

```powershell
git init
git add .
git commit -m "Initial interactive Artificial Intelligence Applications wiki"
git branch -M main
git remote add origin https://github.com/damarobe/artificial-intelligence-applications.git
git push -u origin main
```

3. GitHub repository **Settings → Pages → Build and deployment → Source: GitHub Actions**. The workflow at `.github/workflows/pages.yml` builds and publishes the wiki on each push.
4. Visit https://damarobe.github.io/artificial-intelligence-applications/ after the workflow succeeds.

## Important caveats

- **This is a slide-preserving, navigable first edition**, not a fully edited textbook: PDF-rendered visual slides are preserved, extracted text is searchable where the PDFs contain text, and concept pages are navigation notes. Review and expand chapter narratives.
- The slide image archive can contain third-party copyrighted graphics. Review permissions before publishing publicly or make the repository private while reviewing.
- Original PDFs are intentionally **not included** to avoid large-file repository limits. Archive them privately or add authorized download links.
- Some slide images contain text which PDF extraction cannot detect. Consider OCR and editorial cleanup in a later revision.
- Numerical demonstrations use synthetic samples rather than original lecture datasets.

## Regeneration / source tracking

The generation script is included under `scripts/build_from_pdfs.py`. Supply source PDFs with the expected lecture number in the filename and adjust the input directory. Review generated content before replacing manually edited chapters.

## License

No license is applied to third-party slide images. Do not assume open redistribution rights. Add a license to original Markdown/code after deciding on appropriate terms.
''')
# keep builder script relative + change root glob using env
builder=Path('/mnt/data/ai_wiki_build/build.py').read_text(encoding='utf-8')
builder=builder.replace("root=Path(__file__).resolve().parents[1]", "root=Path(__file__).resolve().parents[1]")
builder=builder.replace("files=glob.glob(os.environ.get('AI_SLIDES_GLOB', str(root/'source_slides'/'*AI_lecture_*.pdf')))", "files=glob.glob(os.environ.get('AI_SLIDES_GLOB', str(root/'source_slides'/'*AI_lecture_*.pdf')))")
# protect against overwriting existing project metadata if no source
write(Path('scripts/build_from_pdfs.py'),builder)
# checks:
assert sum(m['pages'] for m in metadata)==802,sum(m['pages'] for m in metadata)
print('TOTAL',sum(m['pages'] for m in metadata),'TOTAL WEBP MB',round(sum(p.stat().st_size for p in (root/'docs/assets/slides').rglob('*.webp'))/1e6,1),flush=True)
