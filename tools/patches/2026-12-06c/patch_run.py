"""2026-12-06 run 3: heir-aware fem() in 7 blocks + nemesis, neutral 'try again', fate-deck dealer lines for her,
result-card chip numbers bidi, abandoned-battle/war-defeat zeros and plurals, sjSum −0, long toasts wrap.
Usage: python3 patch_run.py WORKDIR  (edits WORKDIR/he.html and WORKDIR/en.html in place)"""
import sys
W=sys.argv[1]
FL="(()=>{try{return fLead04()}catch(e){return false}})()"
NEWFEM="const fem=()=>{try{if(((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)return !!S.look.female;return !!HEROES[S.hero].female}catch(e){return false}};"
OLDFEM="const fem=()=>{try{return !!HEROES[S.hero].female}catch(e){return false}};"
COMMON=[
 ("P2=a=>HE?a[0]:a[1];\n"+OLDFEM,"P2=a=>HE?a[0]:a[1];\n"+NEWFEM,3),
 ("const T=(h,e)=>HE()?h:e;\n"+OLDFEM,"const T=(h,e)=>HE()?h:e;\n"+NEWFEM,1),
 ("const T=(h,e)=>isHe()?h:e;\n"+OLDFEM,"const T=(h,e)=>isHe()?h:e;\n"+NEWFEM,3),
 ("const hF=()=>{try{return !!HEROES[S.hero].female}catch(e){return false}};",
  "const hF=()=>{try{if(((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)return !!S.look.female;return !!HEROES[S.hero].female}catch(e){return false}};",1),
 ("':''}${eh(t)}</span>`).join('');","':''}${eh(t).replace(/^([+\\-−]\\s?[\\d.,]+%?)/,'<bdi dir=\"ltr\">$1</bdi>')}</span>`).join('');",1),
 # daily/duel neutral wording (TX(he,en) inside both docs)
 ("label:TX('נסה שוב','Try again')","label:TX('לנסות שוב','Try again')",1),
 ("TX(gi('share')+' שתף את התוצאה'","TX(gi('share')+' לשתף את התוצאה'",3),
 ("TX(`${esc(E.name)} ניצח. אפשר לנסות שוב כמה פעמים שרוצים,","TX(`הפעם הניצחון הלך ל־${esc(E.name)}. אפשר לנסות שוב כמה פעמים שרוצים,",1),
 ("TX('משהו השתבש. נסה שוב.'","TX('משהו השתבש. אפשר לנסות שוב.'",1),
 ("הדף אותך. נסה שוב בעוד שלוש שעות.","הדף אותך. אפשר לנסות שוב בעוד שלוש שעות.",1),
 ("TX('נסה שוב. להב טוב יותר וכוח רב יותר יעזרו.'","TX('אפשר לנסות שוב. להב טוב יותר וכוח רב יותר יעזרו.'",1),
 ("גיליון הלוחם לא נטען, נסה שוב","גיליון הלוחם לא נטען, אפשר לנסות שוב",1),
 ("״קום,״ אומרת הוטארו. ״ננסה שוב.״","״קדימה,״ אומרת הוטארו. ״ננסה שוב.״",3),
 # abandoned battle: no −0, singular
 ("try{feed(TX(`${P.p}: הצבא עזב את שדה הקרב באמצע · −${lost} חיילים`,`${P.p}: the army left the field mid-battle · −${lost} soldiers`))}catch(e){}toast(TX(`הקרב ב${P.p} ננטש באמצע: נסיגה בלי סדר, ${lost} חיילים אבדו.`,`The battle at ${P.p} was abandoned: a disorderly retreat, ${lost} soldiers lost.`))",
  "try{feed(TX(`${P.p}: הצבא עזב את שדה הקרב באמצע${lost>0?` · −${lost} ${lost===1?'חייל':'חיילים'}`:''}`,`${P.p}: the army left the field mid-battle${lost>0?` · −${lost} ${lost===1?'soldier':'soldiers'}`:''}`))}catch(e){}toast(TX(`הקרב ב${P.p} ננטש באמצע: נסיגה בלי סדר${lost>1?`, ${lost} חיילים אבדו`:lost===1?', חייל אחד אבד':''}.`,`The battle at ${P.p} was abandoned: a disorderly retreat${lost>1?`, ${lost} soldiers lost`:lost===1?', one soldier lost':''}.`))",1),
 ("<span class=\"n\">−${fmtN(lm)}</span>","<span class=\"n\">${lm>0?'−':''}${fmtN(lm)}</span>",1),
 ("<span class=\"n\">−${fmtN(lf)}</span>","<span class=\"n\">${lf>0?'−':''}${fmtN(lf)}</span>",1),
]
HE=[
 ("התחזק בדוג׳ו ובאחוזה ונסה שוב","כדאי להתחזק בדוג׳ו ובאחוזה ולנסות שוב",2),
 ("הקאמי שותקים היום. נסה שוב אחרי","הקאמי שותקים היום. אפשר לנסות שוב אחרי",1),
 ("הצלקת עוד לא דהתה. נסה שוב","הצלקת עוד לא דהתה. אפשר לנסות שוב",1),
 ("התחזק מעט ונסה שוב","קצת יותר כוח, וננסה שוב",1),
 ("say:'ריואי מצביע על הרציף. ״כל סירה הביאה משהו אחר. בחר רשת אחת לאוצר.״'",
  "say:"+FL+"?'ריואי מצביע על הרציף. ״כל סירה הביאה משהו אחר. בחרי רשת אחת לאוצר.״':'ריואי מצביע על הרציף. ״כל סירה הביאה משהו אחר. בחר רשת אחת לאוצר.״'",1),
 ("say:'״שלושה שליחים, שלוש דרכים. רק אחד יגיע. בחר.״'","say:"+FL+"?'״שלושה שליחים, שלוש דרכים. רק אחד יגיע. בחרי.״':'״שלושה שליחים, שלוש דרכים. רק אחד יגיע. בחר.״'",1),
 ("say:'״תפסת יותר ממני. אל תספר לאף אחד. בחר שק.״'","say:"+FL+"?'״תפסת יותר ממני. אל תספרי לאף אחד. בחרי שק.״':'״תפסת יותר ממני. אל תספר לאף אחד. בחר שק.״'",1),
 ("'זה מה שבחרת. השניים האחרים כבר נשכחו.'","'זה מה שבחרת. את השאר כבר אפשר לשכוח.'",1),
 ("feed(`מלחמה ב${ctx.place}: תבוסה · −${lost} חיילים`)","feed(`מלחמה ב${ctx.place}: תבוסה${lost>0?` · −${lost} ${lost===1?'חייל':'חיילים'}`:''}`)",1),
]
EN=[
 ("feed(`War in ${ctx.place}: defeat · −${lost} soldiers`)","feed(`War in ${ctx.place}: defeat${lost>0?` · −${lost} ${lost===1?'soldier':'soldiers'}`:''}`)",1),
]
CSS=("\n<style class=\"toast06c\">/* 2026-12-06c long toasts wrap instead of being cut mid-word */"
     "html body #toast{white-space:normal!important;text-wrap:balance;overflow-wrap:anywhere}</style>\n")
for lang,extra in (('he',HE),('en',EN)):
    p=f'{W}/{lang}.html';d=open(p).read()
    for o,n,c in COMMON+extra:
        k=d.count(o);assert k==c,(lang,o[:70],k,c);d=d.replace(o,n)
        assert d.count(n)>=c
    assert d.count('</body>')>=1
    i=d.rindex('</body>');d=d[:i]+CSS+d[i:]
    open(p,'w').write(d);print(lang,'ok')
