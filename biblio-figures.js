// Démonstrations animées de la Bibliothèque : un bonhomme articulé, en SVG, sans fichier vidéo.
// Chaque mouvement = des poses clés ; les coudes et les genoux sont calculés pour que les membres
// gardent toujours la même longueur. Angles en degrés, 0 = vers la droite, 90 = vers le haut. Sol à y = 106.
const TORSE=50,BRAS=20,JAMBE=32,R=Math.PI/180;
const deg=(p,a,l)=>[p[0]+l*Math.cos(a*R),p[1]-l*Math.sin(a*R)];
// Articulation intermédiaire (coude, genou) ; s = côté du pli (1 ou -1).
function pli(a,b,l,s){
 let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||.01;const m=2*l-.01;
 if(d>m){b=[a[0]+dx*m/d,a[1]+dy*m/d];dx=b[0]-a[0];dy=b[1]-a[1];d=m}
 const h=Math.sqrt(l*l-d*d/4);
 return [a,[a[0]+dx/2-s*dy/d*h,a[1]+dy/2+s*dx/d*h],b];
}
// Pose : H hanche (ou S épaule fixe) · a angle du torse · n angle de la nuque · m mains [proche, loin]
// · p chevilles [proche, loin] · o orteils (décalage) · les listes vont par paires.
const debout={H:[98,40.3],a:88,n:85,p:[[100,104],[96,104]],o:[[11,2],[11,2]]};
const lombes={S:[62,102],a:180,n:172};
const quatre={H:[122,73],a:171,n:176,o:[[9,2],[9,2]]};
const ours=(x,m1,m2,p1,p2)=>({H:[126+x,72],a:173,n:178,m:[[74+m1,104],[74+m2,104]],p:[[148+p1,99],[148+p2,99]],o:[[4,7],[4,7]]});
const MV={
 'dead-bug':{plis:{m:[1,1],p:[-1,-1]},poses:[
  {...lombes,m:[[62,62],[66,62]],p:[[142,70],[139,72]],o:[[3,-9],[3,-9]]},
  {...lombes,m:[[25,88],[66,62]],p:[[142,70],[176,92]],o:[[3,-9],[3,-9]]},
  {...lombes,m:[[62,62],[66,62]],p:[[142,70],[139,72]],o:[[3,-9],[3,-9]]},
  {...lombes,m:[[62,62],[25,88]],p:[[176,92],[139,72]],o:[[3,-9],[3,-9]]}]},
 'bird-dog':{plis:{m:[1,1],p:[1,1]},poses:[
  {...quatre,m:[[73,104],[77,104]],p:[[152,103],[155,103]]},
  {...quatre,m:[[33,60],[77,104]],p:[[152,103],[188,68]],o:[[9,2],[4,9]]},
  {...quatre,m:[[73,104],[77,104]],p:[[152,103],[155,103]]},
  {...quatre,m:[[73,104],[33,60]],p:[[188,68],[155,103]],o:[[4,9],[9,2]]}]},
 'marche-de-l-ours':{plis:{m:[1,1],p:[1,1]},leve:7,poses:[
  ours(12,16,8,8,16),ours(4,-2,8,8,-2),ours(-6,-2,-18,-16,-2),ours(4,-2,8,8,-2)]},
 'pont-fessier':{plis:{m:[1,1],p:[-1,-1]},poses:[
  {S:[46,102],a:180,n:176,m:[[92,105],[92,105]],p:[[128,104],[132,104]],o:[[10,2],[10,2]]},
  {S:[46,102],a:211,n:178,m:[[92,105],[92,105]],p:[[128,104],[132,104]],o:[[10,2],[10,2]]}]},
 'hip-thrust':{plis:{m:[1,1],p:[-1,-1]},banc:[26,70,30,37],charge:'hanche',poses:[
  {S:[58,64],a:142,n:120,p:[[140,104],[144,104]],o:[[10,2],[10,2]]},
  {S:[58,64],a:181,n:150,p:[[140,104],[144,104]],o:[[10,2],[10,2]]}]},
 'squat':{vue:1,plis:{m:[-1,-1],p:[-1,-1]},poses:[
  {...debout,m:[[108,32],[104,32]]},
  {...debout,H:[73,80],a:56,n:70,m:[[140,40],[137,43]]}]},
 'souleve-de-terre-roumain':{vue:1,charge:'mains',plis:{m:[-1,-1],p:[-1,-1]},poses:[
  {...debout,m:[[107,32],[105,32]]},
  {...debout,H:[78,48],a:14,n:22,m:[[117,74],[115,74]]}]},
 'fente-arriere':{vue:1,plis:{m:[-1,-1],p:[-1,-1]},poses:[
  {...debout,m:[[102,33],[98,33]]},
  {...debout,H:[82,71],a:88,n:85,m:[[86,61],[82,61]],p:[[110,104],[38,97]],o:[[11,2],[7,7]]}]}
};
const mix=(a,b,t)=>Array.isArray(a)?a.map((x,i)=>mix(x,b[i],t)):typeof a==='number'?a+(b-a)*t:a;
const f=p=>p.map(q=>q.map(v=>+v.toFixed(1)).join(',')).join(' ');

function image(M,q,t,A,B){
 const S=q.S||deg(q.H,q.a,TORSE),H=q.S?deg(q.S,q.a+180,TORSE):q.H;
 const up=(i,k)=>{if(!M.leve)return 0;const d=Math.abs(A[k][i][0]-B[k][i][0]);return d>1?M.leve*Math.sin(Math.PI*t):0};
 const m=q.m||[[H[0]-10,H[1]-8],[H[0]-10,H[1]-8]],g={};
 for(const i of [0,1]){
  g['m'+i]=pli(S,[m[i][0],m[i][1]-(q.m?up(i,'m'):0)],BRAS,M.plis.m[i]);
  const j=pli(H,[q.p[i][0],q.p[i][1]-up(i,'p')],JAMBE,M.plis.p[i]),e=j[2];
  g['p'+i]=[...j,[e[0]+q.o[i][0],e[1]+q.o[i][1]]];
 }
 g.t=[S,H];g.c=[deg(S,q.n,17)];
 if(M.charge)g.w=[M.charge==='mains'?g.m0[2]:[H[0]+2,H[1]-13]];
 return g;
}
const N=8,MVT=1.3,TENUE=.6; // images par trajet, durée d'un trajet, temps tenu dans chaque pose

module.exports=function(id,titre){
 const M=MV[id],P=M.poses,im=[],kt=[],total=P.length*(MVT+TENUE);let T0=0;
 P.forEach((A,k)=>{const B=P[(k+1)%P.length];
  im.push(image(M,A,0,A,B));kt.push(T0);T0+=TENUE;
  for(let i=0;i<N;i++){const t=i/N,e=t*t*(3-2*t);im.push(image(M,mix(A,B,e),e,A,B));kt.push(T0+MVT*t)}
  T0+=MVT;
 });
 im.push(im[0]);kt.push(total);
 const K=kt.map(x=>+(x/total).toFixed(4)).join(';'),dur=total.toFixed(1)+'s';
 const an=(at,v)=>v.every(x=>x===v[0])?'':`<animate attributeName="${at}" values="${v.join(';')}" keyTimes="${K}" dur="${dur}" repeatCount="indefinite"/>`;
 const li=(k,c)=>{const v=im.map(g=>f(g[k]));return `<polyline class="${c}" points="${v[0]}">${an('points',v)}</polyline>`};
 const ro=(k,r,c)=>{const x=im.map(g=>g[k][0][0].toFixed(1)),y=im.map(g=>g[k][0][1].toFixed(1));return `<circle class="${c}" cx="${x[0]}" cy="${y[0]}" r="${r}">${an('cx',x)}${an('cy',y)}</circle>`};
 return `<svg viewBox="${M.vue?'-28 -40 250 156':'0 2 200 124.8'}" role="img" aria-label="Démonstration animée : ${titre}" data-pose="${(TENUE+MVT+.2).toFixed(1)}">`+
  `<line class="f-sol" x1="-28" x2="222" y1="110" y2="110"/>`+(M.banc?`<rect class="f-banc" x="${M.banc[0]}" y="${M.banc[1]}" width="${M.banc[2]}" height="${M.banc[3]}" rx="4"/>`:'')+
  li('m1','f-l')+li('p1','f-l')+li('t','f-c')+ro('c',8.5,'f-t')+li('p0','f-c')+(M.charge?ro('w',11,'f-w'):'')+li('m0','f-c')+'</svg>';
};
