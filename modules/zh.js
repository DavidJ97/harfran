/* Propre au chinois : evolution de l'ecriture (glyphes anciens) et traces des caracteres (hanzi-writer).
   Insere dans le moteur par build.py, seulement pour les packs qui listent le module zh. */
/* ---------- évolution de l'écriture ---------- */
let GLY=null;
async function glyphs(){if(!GLY){try{GLY=await (await fetch('glyphs.json')).json()}catch(e){GLY={}}}return GLY}
const SCRIPTS=[['oracle','Os oraculaires','vers 1200 av. J.-C.'],['bronze','Bronze','vers 1000 av. J.-C.'],['seal','Petit sceau','vers 220 av. J.-C.'],['clerical','Chancellerie','vers 100 av. J.-C.']];
const ETYPE={pictographic:['Dessin','On a dessiné la chose elle-même.'],ideographic:['Idée','On a dessiné une idée avec des traits.'],pictophonetic:['Sens et son','Une partie donne le sens, l\'autre le son.']};
function evoHTML(x,g){const gl=g[x.c]||{};let k=0;
  const cards=SCRIPTS.filter(([s])=>gl[s]).map(([s,n,d])=>`<div class="glass g" style="animation-delay:${(k++)*.18}s"><div class="pic">${gl[s].svg}</div><b>${n}</b><small>${d}</small></div>`).join('')
    +`<div class="glass g now" style="animation-delay:${k*.18}s"><div class="pic han">${x.c}</div><b>Aujourd'hui</b><small>écriture régulière</small></div>`;
  const t=ETYPE[x.et];
  return `<div class="evo">${cards}</div>${x.e?`<div class="glass ety">${t?`<span class="tag">${t[0]}</span>`:''}<p>${esc(x.e)}</p></div>`:''}
    <div class="src">Formes anciennes : hanzi-glyphs-svg (os oraculaires : Li & Bian, CC BY 4.0 ; autres : CC0). Origine : Make Me a Hanzi.</div>`}

function mkWriter(x,outline){const size=$('target').clientWidth||240;
  writer=HanziWriter.create('target',x.c,{width:size,height:size,padding:size*.08,showOutline:outline,showCharacter:false,
    strokeColor:TH().ink,radicalColor:TH().primary,outlineColor:TH().faint,drawingColor:TH().t3,highlightColor:TH().primary,drawingWidth:Math.max(8,size/16),
    strokeAnimationSpeed:.9,delayBetweenStrokes:300,charDataLoader:(c,ok)=>ok(STROKES[c])})}
