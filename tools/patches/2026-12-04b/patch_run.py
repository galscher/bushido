#!/usr/bin/env python3
"""2026-12-04 (second run): true damage numbers in every hit, defeat-screen grammar, female retainers, plurals with 1,
no "−0 gold" upkeep note, kappa proportion, speech bubble clear of the speed pill, toasts apart,
and 継 heirs speak as themselves in the victory and pressed captions.
Usage: patch_run.py <dir with he.html and en.html>   (applies in place; every replacement must match the expected count)"""
import sys, re
D = sys.argv[1]
ANCHOR = "v31Init();initTitle();show('title');requestAnimationFrame(frame);"

def rep(t, old, new, n=1, name=''):
    c = t.count(old)
    assert c == n, f'{name}: expected {n} of {old[:70]!r}, found {c}'
    return t.replace(old, new)

BLOCK = r"""
/* ===== 2026-12-04b run (tools/patches/2026-12-04b/patch_run.py) ===== */
/* 継 heirs speak as themselves: after a succession the victory and pressed captions carried the founder's name and the
   founder's own lines. Now the heir's name is shown with lines of a younger generation; {m|f} follows the founder's gender. */
{const VH05={w:[['{F} {לימד|לימדה} אותי את המכה הזאת. עכשיו היא שלי.','{F} taught me that blow. Now it is mine.'],['הבית עומד. עוד יום אחד, עוד ניצחון אחד.','The house stands. One more day, one more victory.'],['השם שלי נשמע היום קצת יותר חזק.','My name rang a little louder today.'],['האבות במזבח יכולים לנוח הלילה.','The ancestors at the shrine can rest tonight.']],
 l:[['לא אהיה הדור שבו הבית נפל.','I will not be the generation the house fell.'],['גם {F} {נפל|נפלה} פעם, {וקם|וקמה}. גם אני אקום.','{F} fell once too, and rose. So will I.'],['הדם עוד חם. הקרב עוד לא נגמר.','My blood is still warm. This is not over.']]};
 const he05=((document.getElementById('app')||{}).dir)==='rtl';
 const o=vcCap;vcCap=function(who,text,mine){try{const g=(S&&S.clan&&S.clan.gen)|0,H0=S&&HEROES[S.hero];
  if(mine&&g>1&&H0&&who===H0.name&&S.name&&S.name!==H0.name){const hv=(typeof VC_HERO!=='undefined'&&VC_HERO[H0.id])||{},pool=text===hv.l?VH05.l:VH05.w,pk=pool[Math.floor(Math.random()*pool.length)];
   who=S.name;text=pk[he05?0:1].replace(/\{F\}/g,H0.name).replace(/\{([^|}]*)\|([^}]*)\}/g,(_,m,f)=>H0.female?f:m)}}catch(e){}return o.call(this,who,text,mine)}}
/* the speech bubble never sits under the speed pill (#fspd): world y below the pill when the bubble would cross it */
window.bubPill05=function(V,x,bw,bh){try{const p=document.getElementById('fspd'),c=document.getElementById('cvArena');if(!p||!c||p.hidden||getComputedStyle(p).display==='none'||getComputedStyle(p).visibility==='hidden')return -1e9;
 const pr=p.getBoundingClientRect(),cr=c.getBoundingClientRect();if(!pr.width||!cr.width)return -1e9;const k=cr.width/V.vw,vh=V.vw*c.height/c.width,top=(H-vh)*.9;
 const l=cr.left+(x-bw/2-V.x0)*k,r=cr.left+(x+bw/2-V.x0)*k;if(r<pr.left-4||l>pr.right+4)return -1e9;return top+(pr.bottom+8-cr.top)/k+bh}catch(e){return -1e9}};
/* ===== end 2026-12-04b ===== */
"""

RTDEAL_OLD = "const fixN=s=>(raw>0&&dmg!==raw&&typeof s==='string')?s.replace(new RegExp('(^|[^\\\\d])'+raw+'(?!\\\\d)'),(_,q)=>q+dmg):s;for(const x of buf){try{x[2]=fixN(x[2]);ft(...x)}catch(e){}}for(const x of lb){try{x[0]=fixN(x[0]);lm(...x)}catch(e){}}"
# the numbers shown are the HP really lost: the main number is the total minus the extra blows (second blade, wide cut),
# each extra scaled by the same multiplier; the log's "N damage" follows the main number.
RTDEAL_NEW = ("const fixN=s=>(raw>0&&dmg!==raw&&typeof s==='string')?s.replace(new RegExp('(^|[^\\\\d])'+raw+'(?!\\\\d)'),(_,q)=>q+dmg):s;"
 "const DM5=/^(?:(?:חסימה|קריטי!|Block|Critical!) )?(\\d+)$/,EX5=/^((?:להב שני|חיתוך רחב|Second blade|Wide cut) \\+)(\\d+)$/;let mi5=-1;const ex5=[];"
 "buf.forEach((x,i)=>{const s=x[2];if(typeof s!=='string')return;if(mi5<0&&DM5.test(s))mi5=i;else if(EX5.test(s))ex5.push(i)});"
 "if(raw>0&&mi5>=0){try{const m0=+DM5.exec(buf[mi5][2])[1],k5=dmg/raw;let es=0;for(const i of ex5){const m=EX5.exec(buf[i][2]),v=Math.max(1,Math.round(+m[2]*k5));es+=v;buf[i][2]=m[1]+v}"
 "let mv=dmg-es;if(mv<1){mv=dmg;for(const i of ex5)buf[i]=null}buf[mi5][2]=buf[mi5][2].replace(/\\d+$/,String(mv));"
 "if(mv!==m0){const re=new RegExp('(^|[^\\\\d])'+m0+'(?= (?:נזק|damage))');for(const x of lb)if(typeof x[0]==='string')x[0]=x[0].replace(re,(_,q)=>q+mv)}}catch(e){}"
 "for(const x of buf){if(!x)continue;try{ft(...x)}catch(e){}}for(const x of lb){try{lm(...x)}catch(e){}}}"
 "else{for(const x of buf){try{x[2]=fixN(x[2]);ft(...x)}catch(e){}}for(const x of lb){try{x[0]=fixN(x[0]);lm(...x)}catch(e){}}}")

for L in ('he', 'en'):
    p = f'{D}/{L}.html'; t = open(p).read(); he = L == 'he'
    t = rep(t, RTDEAL_OLD, RTDEAL_NEW, name='rtDeal')
    # female retainer is announced as a woman in the 助太刀 cut-in
    if he: t = rep(t, "best={n:r.name,p,kj:'נאמן'}", "best={n:r.name,p,f:!!(r.look&&r.look.female),kj:(r.look&&r.look.female)?'נאמנה':'נאמן'}", name='retF')
    else:  t = rep(t, "best={n:r.name,p,kj:'Retainer'}", "best={n:r.name,p,f:!!(r.look&&r.look.female),kj:'Retainer'}", name='retF')
    # no "−0 gold" upkeep note every day with an empty treasury
    t = rep(t, "S.gold-=pay;if(notes)notes.push(T46(`治", "S.gold-=pay;if(notes&&pay>0)notes.push(T46(`治", name='upkeep')
    # plurals with 1 (shared TX pairs)
    t = rep(t, "TX(`אחרי עוד ${Y.w+5-(S.wins||0)} ניצחונות`,`After ${Y.w+5-(S.wins||0)} more wins`)",
            "((n)=>TX(n==1?'אחרי עוד ניצחון אחד':`אחרי עוד ${n} ניצחונות`,n==1?'After 1 more win':`After ${n} more wins`))(Y.w+5-(S.wins||0))", name='yr')
    t = rep(t, "stxT(`${S.wins||0} ניצחונות · ${S.champs||0} אלופים · דור ${(S.clan&&S.clan.gen)||1}`,`${S.wins||0} wins · ${S.champs||0} champions · generation ${(S.clan&&S.clan.gen)||1}`",
            "stxT(`${(S.wins|0)==1?'ניצחון אחד':(S.wins|0)+' ניצחונות'} · ${(S.champs|0)==1?'אלוף אחד':(S.champs|0)+' אלופים'} · דור ${(S.clan&&S.clan.gen)||1}`,`${(S.wins|0)==1?'1 win':(S.wins|0)+' wins'} · ${(S.champs|0)==1?'1 champion':(S.champs|0)+' champions'} · generation ${(S.clan&&S.clan.gen)||1}`", name='stx')
    if he:
        t = rep(t, "עוד ${S.shrine.left} קרבות.", "${S.shrine.left==1?'עוד קרב אחד':'עוד '+S.shrine.left+' קרבות'}.", name='shrine')
        t = rep(t, "(${S.cf.trauma.left} קרבות)", "(${S.cf.trauma.left==1?'קרב אחד':S.cf.trauma.left+' קרבות'})", name='trauma')
        t = rep(t, "${r.kills||0} הרוגים · ${r.wins||0} ניצחונות", "${(r.kills|0)==1?'הרוג אחד':(r.kills|0)+' הרוגים'} · ${(r.wins|0)==1?'ניצחון אחד':(r.wins|0)+' ניצחונות'}", name='retCard')
        t = rep(t, "בעוד ${S.fronts.warn} ימים", "${S.fronts.warn==1?'מחר':'בעוד '+S.fronts.warn+' ימים'}", name='fronts')
        # a province falls: gender- and number-neutral (the conqueror may be "the enemies", "the alliance", a lord...)
        t = rep(t, "feed(`${by||'האויב'} כבש את ${c?c.n:'מחוז'}. ההחלטה", "feed(`${c?'המחוז '+c.n:'מחוז'} נפל בידי ${by||'האויב'}. ההחלטה", name='fallFeed')
        t = rep(t, "<h2 class=\"lose\">${O.by} כבש את ${c.n}</h2>", "<h2 class=\"lose\">${c.n} נפל בידי ${O.by}</h2>", name='fallH2')
        t = rep(t, "provLose(id,`${O.by} התבצר ב${c?c.n:''}.", "provLose(id,`הכובשים (${O.by}) התבצרו ב${c?c.n:''}.", name='dugIn')
        t = rep(t, "feed(`מפלה קשה: −${fmtN(lostG)} זהב${c?`, ${c.n} נכבשה`:''}, −6 כבוד`)",
                "feed(`מפלה קשה: ${lostG>0?`−${fmtN(lostG)} זהב, `:''}${c?`המחוז ${c.n} נכבש, `:''}−6 כבוד`)", name='bdFeed')
        t = rep(t, "האויבים מנצלים את החולשה: −${fmtN(lostG)} זהב${c?`, המחוז ${c.n} נכבש (אתה תחליט אם לשחרר אותו, לשלם כופר או לוותר)`:''}, −${ls} חיילים, −6 כבוד, −8 מורל.",
                "האויבים מנצלים את החולשה: ${[lostG>0?`−${fmtN(lostG)} זהב`:'',c?`המחוז ${c.n} נכבש (ההחלטה שלך: לשחרר אותו, לשלם כופר או לוותר)`:'',ls>0?(ls==1?'−1 חייל':`−${ls} חיילים`):'','−6 כבוד','−8 מורל'].filter(Boolean).join(', ')}.", name='bdText')
    else:
        t = rep(t, "another ${S.shrine.left} fights.", "${S.shrine.left==1?'one more fight':'another '+S.shrine.left+' fights'}.", name='shrine')
        t = rep(t, "(${S.cf.trauma.left} fights)", "(${S.cf.trauma.left==1?'1 fight':S.cf.trauma.left+' fights'})", name='trauma')
        t = rep(t, "${r.kills||0} kills · ${r.wins||0} victories", "${(r.kills|0)==1?'1 kill':(r.kills|0)+' kills'} · ${(r.wins|0)==1?'1 victory':(r.wins|0)+' victories'}", name='retCard')
        t = rep(t, "in ${S.fronts.warn} days", "${S.fronts.warn==1?'tomorrow':'in '+S.fronts.warn+' days'}", name='fronts')
        t = rep(t, "${S.coal.left} more victories until it strikes", "${S.coal.left==1?'1 more victory':S.coal.left+' more victories'} until it strikes", name='coal')
        t = rep(t, "feed(`Heavy defeat: −${fmtN(lostG)} gold${c?`, ${c.n} Conquered`:''}, −6 honor`)",
                "feed(`Heavy defeat: ${lostG>0?`−${fmtN(lostG)} gold, `:''}${c?`${c.n} captured, `:''}−6 honor`)", name='bdFeed')
        t = rep(t, "The enemies exploit the weakness: −${fmtN(lostG)} gold${c?`, the province of ${c.n} was captured (you decide whether to free it, pay a ransom or give it up)`:''}, −${ls} soldiers, −6 honor, −8 morale.",
                "The enemies exploit the weakness: ${[lostG>0?`−${fmtN(lostG)} gold`:'',c?`the province of ${c.n} was captured (you decide whether to free it, pay a ransom or give it up)`:'',ls>0?(ls==1?'−1 soldier':`−${ls} soldiers`):'','−6 honor','−8 morale'].filter(Boolean).join(', ')}.", name='bdText')
    # proportions: a kappa is a small river creature, not as tall as a samurai
    t = rep(t, "for(const[id,s]of[['oni_red',1.1],['oni_blue',1.1],['shuten',1.14],['ushioni',1.08]])", "for(const[id,s]of[['oni_red',1.1],['oni_blue',1.1],['shuten',1.14],['ushioni',1.08],['kappa',.78]])", name='kappa')
    # speech bubble clear of the speed pill; two toasts no longer overlap
    t = rep(t, "y=Math.max(GROUND-205,V.y0+bh+6)", "y=Math.max(GROUND-205,V.y0+bh+6,window.bubPill05?bubPill05(V,x,bw,bh):-1e9)", name='bubble')
    t = rep(t, "+ 42px)!important}", "+ 62px)!important}", name='toast')
    t = rep(t, ANCHOR, BLOCK + ANCHOR, name='anchor')
    open(p, 'w').write(t); print(L, 'ok')
