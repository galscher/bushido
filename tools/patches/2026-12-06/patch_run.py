#!/usr/bin/env python3
"""2026-12-06 run: femLbl06 gaps, saga Act I feminine (sgFem07), female rival persona, plurals, RTL fixes.
usage: patch_run.py <work dir with he.html en.html> <saga_act1_fem.txt>"""
import sys, json
W = sys.argv[1]
he = open(W + '/he.html').read(); en = open(W + '/en.html').read()
def rep(d, a, b, n=1):
    c = d.count(a); assert c == n, (a[:60], c); return d.replace(a, b)

# ---- 1. femLbl06: kanji/emoji prefix before the verb, more verbs and phrases (he only)
he = rep(he, "const m=/^([״\"]?)([א-ת]+)(:?)(?=[\\s:.,]|$)/.exec(t);",
              "const m=/^((?:[^\\u0590-\\u05FF\\s]+\\s+)*[״\"]?)([א-ת]+)(:?)(?=[\\s:.,]|$)/.exec(t);")
he = rep(he, "'השאר':'השאירי','לך':'לכי'};",
 "'השאר':'השאירי','לך':'לכי',\n  'ותר':'ותרי','בקר':'בקרי','הצג':'הציגי','כבה':'כבי','חסל':'חסלי','אמור':'אמרי','שאל':'שאלי','השלך':'השליכי','מכור':'מכרי',\n  'חפש':'חפשי','רכב':'רכבי','תמוך':'תמכי','מסור':'מסרי','ספר':'ספרי'};")
he = rep(he, "['נצח וההפיכה','נצחי וההפיכה'],['תתכונן ותחזור','תתכונני ותחזרי']];",
 "['נצח וההפיכה','נצחי וההפיכה'],['תתכונן ותחזור','תתכונני ותחזרי'],\n  ['כשתתחזק','כשתתחזקי'],['אני כבר מסתדר','אני כבר מסתדרת'],['ורשום את','ורשמי את'],['אני מוביל','אני מובילה'],[': חסל את',': חסלי את'],\n  ['המשך בדרך','המשיכי בדרך'],['המשך במצור','המשיכי במצור'],['המשך לשלוט','המשיכי לשלוט'],['שאתה זוכר','שאת זוכרת'],['אמונים. שמור על','אמונים. שמרי על']];")
# fate deck reshuffle button
he = rep(he, "mkBtn('בקש ערבוב (נימוס)'", "mkBtn((()=>{try{return fLead04()}catch(e){return false}})()?'בקשי ערבוב (נימוס)':'בקש ערבוב (נימוס)'")
# mounted charge sub-text
he = rep(he, "sub:`הסוס חוזר לזירה ואתה מכה מגבו", "sub:`הסוס חוזר לזירה ו${(()=>{try{return fLead04()}catch(e){return false}})()?'את':'אתה'} מכה מגבו")

# ---- 2. plurals with 1
he = rep(he, "${S.grudges.length?`${S.grudges.length} אויבים נוטרים לך טינה`", "${S.grudges.length?(S.grudges.length==1?'אויב אחד נוטר לך טינה':`${S.grudges.length} אויבים נוטרים לך טינה`)")
en = rep(en, "${S.grudges.length?`${S.grudges.length} enemies bear you a grudge`", "${S.grudges.length?(S.grudges.length==1?'One enemy bears you a grudge':`${S.grudges.length} enemies bear you a grudge`)")
he = rep(he, "out.push(`הפלת ${mine} אויבים בעצמך. +${gain}", "out.push(`הפלת ${mine==1?'אויב אחד':mine+' אויבים'} בעצמך. +${gain}")
he = rep(he, "else out.push(`הפלת ${mine} אויבים בעצמך (סה״כ", "else out.push(`הפלת ${mine==1?'אויב אחד':mine+' אויבים'} בעצמך (סה״כ")
en = rep(en, "out.push(`You felled ${mine} enemies yourself. +${gain}", "out.push(`You felled ${mine==1?'one enemy':mine+' enemies'} yourself. +${gain}")
en = rep(en, "else out.push(`You felled ${mine} enemies yourself (total", "else out.push(`You felled ${mine==1?'one enemy':mine+' enemies'} yourself (total")

# ---- 3. RTL / layout
for nm in ('he', 'en'):
    d = he if nm == 'he' else en
    d = rep(d, "c.innerHTML=`+${typeof fmtN==='function'?fmtN(d):d} ${gi('trophy')}`", "c.innerHTML=`<bdi dir=\"ltr\">+${typeof fmtN==='function'?fmtN(d):d}</bdi> ${gi('trophy')}`")
    # ‹ › are bidi-mirrored: the same character points outward in both directions
    d = rep(d, "${T('חדש יותר','Newer')}\">${HE?'›':'‹'}</button>", "${T('חדש יותר','Newer')}\">‹</button>")
    d = rep(d, "${T('ישן יותר','Older')}\">${HE?'‹':'›'}</button>", "${T('ישן יותר','Older')}\">›</button>")
    if nm == 'he': he = d
    else: en = d
# CSS: add after the first </style> only
for nm in ('he', 'en'):
    d = he if nm == 'he' else en
    k = d.index('</style>'); d = d[:k] + "\n/* 2026-12-06 sumo round pill stays on one line */ .hdr>.tag.mini{white-space:nowrap;flex:none}\n" + d[k:]
    if nm == 'he': he = d
    else: en = d

# ---- 4. a woman as the rival (he): persona title and labels
he = rep(he, "היריב: ${rvName()}, ${PERS[S.kage.pers].n}", "${rvFem05()?'היריבה':'היריב'}: ${rvName()}, ${PERS[S.kage.pers].n}")
he = rep(he, "rowIcon('crown',`היריב: ${rvName()}`", "rowIcon('crown',`${(()=>{try{return rvFem05()}catch(e){return false}})()?'היריבה':'היריב'}: ${rvName()}`")

PERS0 = "const PERS={merchant:{n:'סוחר ערמומי',m:{trade:1.6,craft:1.5}},warlord:{n:'מצביא אכזר',m:{border:1.6,bribe:1.5}},courtier:{n:'איש חצר מתוחכם',m:{poach:1.6,rumor:1.5}}};"
he = rep(he, PERS0, PERS0 + "\n/* 2026-12-06 女 a woman as the rival: feminine persona title */ try{const N07={merchant:'סוחרת ערמומית',warlord:'מצביאה אכזרית',courtier:'אשת חצר מתוחכמת'};for(const k in N07){const m=PERS[k].n,f=N07[k];Object.defineProperty(PERS[k],'n',{get:()=>{try{return rvFem05()?f:m}catch(e){return m}},enumerable:true,configurable:true})}}catch(e){}")

# ---- 5. saga Act I feminine block (sgFem07), he only, after femLbl06
L = [l.rstrip('\n') for l in open(sys.argv[2])]
pairs = []
for k, l in enumerate(L):
    if l.startswith('=> ') and '(same' not in l and ' ... ' not in l and '(sub-text' not in L[k-1]:
        pairs.append([L[k-1], l[3:]])
pairs += [['תסתכל טוב: תשעה צללים', 'תסתכלי טוב: תשעה צללים'],
          ['״תגיד לבת שלי, נאוטורה, שהבית של אִי לא נגמר איתי.״ אתה מבטיח.', '״תגידי לבת שלי, נאוטורה, שהבית של אִי לא נגמר איתי.״ את מבטיחה.'],
          ['אתה מגיע לאוהל לפני כולם.', 'את מגיעה לאוהל לפני כולם.'],
          ['נובונאגה מסתכל עליך ארוכות, ואומר מילה אחת: ״שימושי.״', 'נובונאגה מסתכל עלייך ארוכות, ואומר מילה אחת: ״שימושית.״'],
          ['>מה תעשה?<', '>מה תעשי?<']]
for a, b in pairs:
    if a.startswith('>'): continue
    assert he.count(a) >= 1, ('saga key missing', a[:50])
print('saga pairs', len(pairs))
blk = """
/* ===== 女 sgFem07: the saga's Act I speaks to a woman at the head of the house =====
   Hebrew only, when fLead04() (Tomoe, or a daughter who inherited): exact-substring swaps in the saga's dialogs
   (marked by the 物語 header) and its choice labels/sub-texts. Text only. Acts II–IV still to do. */
{const sgFem07=1;
 const HE07=((document.getElementById('app')||{}).dir)==='rtl';
 const T07=%s;
 const e07=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
 const lead07=()=>{try{return !!fLead04()}catch(e){return false}};
 const sw07=(t,esc)=>{if(typeof t!=='string'||!t)return t;for(const[a,b]of T07){const x=esc&&!/[<>]/.test(a),k=x?e07(a):a;if(t.includes(k))t=t.split(k).join(x?e07(b):b)}return t};
 const saga07=h=>typeof h==='string'&&h.includes('物語 · ');
 if(HE07){
  const om=modal;modal=function(html){try{if(saga07(html)&&lead07()){const a=[...arguments];a[0]=sw07(html,1);return om.apply(this,a)}}catch(e){}return om.apply(this,arguments)};
  const oc=choice;choice=function(html,opts){try{if(saga07(html)&&lead07()){const a=[...arguments];a[0]=sw07(html,1);
   if(Array.isArray(opts))a[1]=opts.map(x=>x&&typeof x==='object'&&!Array.isArray(x)?Object.assign({},x,'label' in x?{label:sw07(x.label)}:{},'sub' in x?{sub:sw07(x.sub)}:{}):x);
   return oc.apply(this,a)}}catch(e){}return oc.apply(this,arguments)}}
 if(false)window.__sg07={sw07,T07};
}
/* ===== end sgFem07 ===== */
""" % json.dumps(pairs, ensure_ascii=False)
# inside the saga's own scope (modal is not visible at the end of the script), right after sgReread
he = rep(he, "/* the hub card replaces the old ten-chapter card */", blk + "/* the hub card replaces the old ten-chapter card */")
open(W + '/he.html', 'w').write(he); open(W + '/en.html', 'w').write(en); print('ok')
