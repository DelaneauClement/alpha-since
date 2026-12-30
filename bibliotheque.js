// La Bibliothèque (30 décembre 2026), page /bibliotheque : le lexique des mots techniques.
// 1. Les mouvements, avec leur démonstration animée (biblio-figures.js). 2. Les mots de l'entraînement.
// Les consignes reprennent celles de defi-data.js et prog-data.js.
const figure=require('./biblio-figures.js');
const OLD='https://alpha-since.vercel.app';
// [adresse, nom, traduction, ce que ça travaille, consignes, repère]
const MVTS=[
 ['dead-bug','Dead bug','« L’insecte sur le dos »','Abdominaux profonds',['Sur le dos, bras vers le plafond, genoux pliés à 90° au-dessus des hanches.','Tends lentement un bras derrière la tête et la jambe opposée, sans les poser.','Reviens au centre, change de côté.'],'Le bas du dos reste collé au sol. S’il décolle, réduis l’amplitude.'],
 ['bird-dog','Bird dog','« L’oiseau et le chien »','Dos, fessiers, équilibre',['À quatre pattes, mains sous les épaules, genoux sous les hanches.','Tends lentement un bras devant et la jambe opposée derrière.','Tiens 2 secondes, reviens, change de côté.'],'Le dos reste plat comme une table : on pourrait y poser un verre d’eau.'],
 ['marche-de-l-ours','Marche de l’ours','« Bear crawl » en anglais','Ventre, épaules, coordination',['À quatre pattes, décolle les genoux de quelques centimètres.','Avance une main et le pied opposé, d’un petit pas.','Continue de l’autre côté, puis repars en arrière.'],'Les genoux restent près du sol et le bassin ne se balance pas.'],
 ['pont-fessier','Pont fessier','« Glute bridge » en anglais','Fessiers, arrière des cuisses',['Sur le dos, genoux pliés, pieds à plat près des fesses.','Monte le bassin en serrant les fessiers, tiens 1 seconde.','Redescends en 2 à 3 secondes.'],'Ce sont les fessiers qui poussent, pas le bas du dos.'],
 ['hip-thrust','Hip thrust','« Poussée de hanches »','Fessiers',['Haut du dos contre un banc ou un canapé, la charge sur les hanches.','Monte le bassin jusqu’à aligner épaules, hanches et genoux.','Serre 1 seconde, redescends en contrôlant.'],'Le menton reste rentré : ce sont les fessiers qui montent la charge.'],
 ['squat','Squat','« S’accroupir »','Cuisses, fessiers',['Pieds écartés comme les épaules, pointes légèrement ouvertes.','Descends comme pour t’asseoir, dos droit.','Remonte en poussant dans tout le pied.'],'Les talons restent au sol, les genoux suivent la direction des pieds.'],
 ['souleve-de-terre-roumain','Soulevé de terre roumain','« RDL » en abrégé','Arrière des cuisses, fessiers, dos',['Debout, genoux légèrement fléchis, la charge devant les cuisses.','Recule les fesses et penche le buste, la charge glisse le long des jambes.','Remonte en poussant les hanches vers l’avant.'],'Tu sens l’arrière des cuisses s’étirer. Le dos ne s’arrondit jamais.'],
 ['fente-arriere','Fente arrière','« Reverse lunge » en anglais','Cuisses, fessiers, équilibre',['Debout, fais un grand pas en arrière.','Descends jusqu’à ce que le genou arrière frôle le sol, buste droit.','Reviens en poussant dans le talon avant, change de jambe.'],'Le genou avant ne part pas vers l’intérieur.']
];
// [adresse, mot, définition, exemple]
const MOTS=[
 ['gainage','Gainage','Garder le tronc solide pendant que le reste du corps bouge ou tient une position.','La planche : tu ne bouges pas, et pourtant tout ton ventre travaille.'],
 ['repetition-serie','Répétition et série','Une répétition, c’est le mouvement fait une fois. Une série, c’est plusieurs répétitions à la suite, avant de te reposer.','3 × 10 squats : 10 squats, repos, et cela trois fois.'],
 ['rir','RIR','« Répétitions en réserve » : combien de répétitions propres tu aurais encore pu faire en t’arrêtant.','RIR 2 : tu poses la charge alors qu’il t’en restait deux.'],
 ['1rm','1RM ou charge max','La charge la plus lourde que tu peux soulever une seule fois, proprement. On peut l’estimer sans la tenter.','À 70 % d’un 1RM de 50 kg, tu travailles avec 35 kg. <a href="/outils">Estimer ma charge max</a>'],
 ['tempo','Tempo','La vitesse du mouvement, en secondes.','Sur un soulevé de terre, 2-0-2 : 2 secondes pour monter, pas de pause, 2 secondes pour redescendre.'],
 ['excentrique','Phase excentrique','Le moment où le muscle freine la charge en s’allongeant. On dit aussi « la négative ».','La descente d’une traction, quand tu retiens ton poids.'],
 ['hiit','HIIT','Des efforts intenses et courts, séparés par des récupérations courtes.','40 secondes d’effort, 20 secondes de repos. <a href="/conseils/hiit-tabata-comprendre">Lire l’article</a>'],
 ['tabata','Tabata','Un format de HIIT très court et très intense : 20 secondes d’effort, 10 secondes de repos, 8 fois.','4 minutes en tout. <a href="/conseils/hiit-tabata-comprendre">Lire l’article</a>'],
 ['zone-2','Zone 2','Un effort d’endurance facile, que tu peux tenir longtemps.','Tu cours et tu peux encore parler par phrases complètes.']
];
const CSS=`
.lx-idx{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:28px 0 0;padding:0}
.lx-idx a{display:flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(228,225,184,.4);color:var(--cream);font-weight:700;text-decoration:none}
.lx-idx a:hover,.lx-idx a:focus-visible{background:var(--y);border-color:var(--y);color:var(--ink)}
.lx-g{display:grid;gap:56px 32px;margin-top:36px}
.lx-m{scroll-margin-top:96px;min-width:0}
.lx-f{position:relative;border-radius:18px;overflow:hidden;background:var(--ink)}
.lx-f svg{display:block;width:100%;height:auto}
.lx-f polyline{fill:none;stroke-width:8;stroke-linecap:round;stroke-linejoin:round}
.f-c{stroke:var(--cream)}.f-t{fill:var(--cream)}.f-l{stroke:var(--khaki)}
.f-sol{stroke:rgba(228,225,184,.3);stroke-width:1.5}.f-banc{fill:var(--olive)}
.f-w{fill:var(--y)}
.lx-b{position:absolute;right:10px;top:10px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(228,225,184,.45);background:var(--ink);color:var(--cream);font:700 15px 'Roboto Condensed',sans-serif;cursor:pointer}
.lx-m h3{margin:20px 0 0;font:400 32px/1.1 Anton,Impact,sans-serif;text-transform:uppercase}
.lx-s{margin:6px 0 0;font-weight:700;color:var(--olive)}
.lx-m ol{margin:14px 0 0;padding-left:22px;line-height:1.5}
.lx-m li+li{margin-top:6px}
.lx-r{margin:14px 0 0;line-height:1.5}
.lx-w{margin:32px 0 0}
.lx-w>div{scroll-margin-top:96px;padding:22px 0;border-top:1px solid var(--ink)}
.lx-w dt{font:400 27px/1.15 Anton,Impact,sans-serif;text-transform:uppercase}
.lx-w dd{margin:8px 0 0;max-width:38em;line-height:1.5}
.lx-w a{color:inherit;font-weight:700}
@media (min-width:760px){.lx-g{grid-template-columns:1fr 1fr}.lx-w>div{display:grid;grid-template-columns:260px 1fr;column-gap:32px}.lx-w dt{grid-row:1/3}}
`;
const JS=`(function(){var r=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
[].forEach.call(document.querySelectorAll('.lx-f'),function(f){var s=f.querySelector('svg'),b=f.querySelector('button'),n=b.getAttribute('data-n');if(!s.pauseAnimations)return;b.hidden=false;
function e(){var p=s.animationsPaused();b.textContent=p?'Lire':'Pause';b.setAttribute('aria-label',(p?'Lire':'Mettre en pause')+' la démonstration : '+n)}
if(r){s.pauseAnimations();s.setCurrentTime(+s.getAttribute('data-pose'))}e();
b.addEventListener('click',function(){s.animationsPaused()?s.unpauseAnimations():s.pauseAnimations();e()})})})()`;

module.exports=function(T){
 const die=m=>{console.error('BIBLIOTHEQUE',m);process.exit(1)};
 const C=T['Conseils.html'],a=C.indexOf('<section class="a-sec t-ink a-pghead">'),z=C.indexOf('<footer ');
 if(a<0||z<a)die('gabarit Conseils introuvable');
 let head=C.slice(0,a);
 const TITLE='Bibliothèque des mots du sport, en images | Alpha Since';
 const DESC='Dead bug, bird dog, RIR, tempo… Les mots techniques de la musculation expliqués simplement, avec une démonstration animée de chaque mouvement.';
 const rep=(re,v)=>{if((head.match(re)||[]).length!==1)die('balise '+re);head=head.replace(re,v)};
 rep(/<title>[^<]*<\/title>/g,'<title>'+TITLE+'</title>');
 rep(/<meta property="og:title" content="[^"]*">/g,'<meta property="og:title" content="'+TITLE+'">');
 rep(/<meta property="og:description" content="[^"]*">/g,'<meta property="og:description" content="'+DESC+'">');
 rep(/<meta name="description" content="[^"]*">/g,'<meta name="description" content="'+DESC+'">');
 rep(/(<meta property="og:url" content="[^"]*?)\/conseils">/g,'$1/bibliotheque">');
 rep(/(<link rel="canonical" href="[^"]*?)\/conseils">/g,'$1/bibliotheque">');
 head=head.split(' aria-current="page"').join('').replace('</head>',()=>'<style>'+CSS+'</style>\n</head>');
 const idx=[...MVTS,...MOTS].map(m=>`<li><a href="#${m[0]}">${m[1]}</a></li>`).join('');
 const mv=MVTS.map(([id,n,tr,z,c,r])=>`<article class="lx-m" id="${id}"><div class="lx-f">${figure(id,n)}<button class="lx-b" type="button" data-n="${n}" hidden>Pause</button></div><h3>${n}</h3><p class="lx-s">${tr} · ${z}</p><ol>${c.map(x=>'<li>'+x+'</li>').join('')}</ol><p class="lx-r"><b>Le bon repère :</b> ${r}</p></article>`).join('\n');
 const mo=MOTS.map(([id,n,d,e])=>`<div id="${id}"><dt>${n}</dt><dd>${d}</dd><dd><b>Exemple :</b> ${e}</dd></div>`).join('\n');
 T['Bibliotheque.html']=head+
  `<section class="a-sec t-ink a-pghead"><div class="a-wrap"><p class="a-kick a-crumb"><a href="/conseils">Conseils</a> · Bibliothèque</p><h1 class="a-h1 a-h1-sm">Bibliothèque</h1><p class="a-lead">Les mots du sport, expliqués simplement. Touche un mot, regarde le mouvement, essaie.</p><ul class="lx-idx">${idx}</ul></div></section>
<section class="a-sec t-cream"><div class="a-wrap"><h2 class="a-h2">Les mouvements</h2><div class="lx-g">${mv}</div><p class="a-lead" style="margin-top:56px">Un mouvement te fait mal ? Arrête-le, et demande l’avis d’un professionnel de santé.</p></div></section>
<section class="a-sec t-khaki"><div class="a-wrap"><h2 class="a-h2">Les mots de l’entraînement</h2><dl class="lx-w">${mo}</dl></div></section>
`+C.slice(z).replace('</body>',()=>'<script>'+JS+'</script>\n</body>');
 // Liens : menu et pied de page de tout le site.
 let n=0,p=0;const L='<li><a href="/conseils"><b>Conseils</b>',P='<a href="/outils">Outils gratuits</a>';
 for(const k in T){if(!k.endsWith('.html')||typeof T[k]!=='string')continue;
  if(T[k].includes(L)){n++;T[k]=T[k].replace(L,()=>'<li><a href="/bibliotheque"><b>Bibliothèque</b><span>Les mots du sport, en images</span></a></li>\n'+L)}
  if(T[k].includes(P)){p++;T[k]=T[k].replace(P,()=>P+'<a href="/bibliotheque">Bibliothèque</a>')}}
 if(!n||!p)die('menu ou pied de page introuvable');
 if(!T['sitemap.xml'].includes('</urlset>'))die('sitemap');
 T['sitemap.xml']=T['sitemap.xml'].replace('</urlset>','<url><loc>'+OLD+'/bibliotheque</loc></url>\n</urlset>');
 console.log('BIBLIOTHEQUE ok',MVTS.length,'mouvements,',MOTS.length,'mots, menu',n,'pages, pied de page',p);
};
