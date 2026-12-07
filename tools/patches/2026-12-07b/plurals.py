R={'he':[("${p45batch()} מנות בכל רקיחה · ${p45slots()} שימושים בכל קרב","${p45batch()===1?'מנה אחת':p45batch()+' מנות'} בכל רקיחה · ${p45slots()===1?'שימוש אחד':p45slots()+' שימושים'} בכל קרב"),
 ("T(n+' תרופות במלאי · '+c+' ניתנות להכנה',n+' in stock · '+c+' can be brewed')","T((n===1?'תרופה אחת':n+' תרופות')+' במלאי · '+(c===1?'אחת ניתנת':c+' ניתנות')+' להכנה',n+' in stock · '+c+' can be brewed')"),
 ("${fee>0?'−'+fmtN(fee)+' זהב לרופאים ולכופר · ':''}","${fee>0?'<bdi dir=\"ltr\">−'+fmtN(fee)+'</bdi> זהב לרופאים ולכופר · ':''}")],
 'en':[("${p45batch()} doses per brew · ${p45slots()} uses per fight","${p45batch()} dose${p45batch()===1?'':'s'} per brew · ${p45slots()} use${p45slots()===1?'':'s'} per fight"),
 ("T(n+' תרופות במלאי · '+c+' ניתנות להכנה',n+' in stock · '+c+' can be brewed')","T((n===1?'תרופה אחת':n+' תרופות')+' במלאי · '+(c===1?'אחת ניתנת':c+' ניתנות')+' להכנה',n+' in stock · '+c+' can be brewed')")]}
for f,L in R.items():
    s=open(f+'.html').read()
    for a,b in L:
        assert s.count(a)==1,(f,a[:40],s.count(a));s=s.replace(a,b)
    open(f+'.html','w').write(s);print(f,'ok')
