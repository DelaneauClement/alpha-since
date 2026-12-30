// Conseils par situation (30 décembre 2026) : en haut de /conseils, les articles se choisissent
// par situation (« Je reprends après… »). L'inscription par e-mail passe juste en dessous.
// Pour ajouter une situation : une ligne dans RAYONS, avec un article déjà publié.
const RAYONS=[
 ['arrete-le-sport-ai-je-tout-perdu','une longue pause','Ce que tu as perdu, ce que ton corps a gardé'],
 ['reprendre-musculation-apres-blessure','une blessure','Les étapes pour revenir sans rechuter'],
 ['reprendre-sport-apres-accouchement','un accouchement','Par où commencer, sans brûler les étapes'],
 ['mal-de-dos-renforcement','un mal de dos','Bouger, se renforcer, savoir quand consulter'],
 ['fetes-garder-la-forme','les fêtes','En deux semaines, tu ne perds presque rien']
];
const F='<span class="a-go"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="13 6 19 12 13 18"></polyline></svg></span>';
const CSS=`
.a-bib{margin:36px 0 0}
.a-bib-t{margin:0 0 10px;font:700 20px/1.3 'Roboto Condensed',sans-serif;color:var(--y)}
.a-bib ul{list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(228,225,184,.28)}
.a-bib li{border-top:1px solid rgba(228,225,184,.28)}
.a-bib a{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 0;color:var(--cream);text-decoration:none}
.a-bib b{display:block;font:400 27px/1.15 Anton,Impact,sans-serif;text-transform:uppercase}
.a-bib a>span:first-child>span{display:block;margin-top:4px;font-size:17px;line-height:1.35;opacity:.85}
.a-bib a:hover b,.a-bib a:focus-visible b{color:var(--y)}
p.a-bib-l{margin:20px 0 0;font-size:18px;line-height:1.5}
.a-bib .a-bib-l a{display:inline;padding:0;color:var(--y);font-weight:700;text-decoration:underline;text-underline-offset:3px}
.a-bib+.a-next{margin-top:44px}
`;
module.exports=function(T){
 const C='Conseils.html',die=m=>{console.error('REPRISE',m);process.exit(1)};
 const one=(a,b)=>{if(T[C].split(a).length!==2)die('repère introuvable : '+a);T[C]=T[C].replace(a,()=>b)};
 for(const [s] of RAYONS)if(!T['conseils/'+s+'.html'])die('article absent : '+s);
 one('<p class="a-lead">S’entraîner, récupérer, reprendre après une pause. Un nouvel article chaque dimanche à 20 h.</p>',
  '<p class="a-lead">Tu t’es arrêté ? Peu importe pourquoi. Trouve ta situation, et repars.</p>\n'+
  '<nav class="a-bib" aria-labelledby="bib-t"><h2 class="a-bib-t" id="bib-t">Je reprends après…</h2><ul>'+
  RAYONS.map(([s,t,d])=>`<li><a href="/conseils/${s}"><span><b>${t}</b><span>${d}</span></span>${F}</a></li>`).join('')+'</ul>'+
  '<p class="a-bib-l">Dead bug, RIR, tempo… un mot t’échappe ? <a href="/bibliotheque">Ouvre la Bibliothèque</a></p></nav>');
 T['site.css']+=CSS;
 console.log('REPRISE ok',RAYONS.length,'situations');
};
