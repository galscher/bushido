/* ===== 女 femLbl06: Hebrew choice buttons speak to a woman at the head of the house =====
   When Tomoe (or a daughter who inherited) leads, the masculine imperative that opens a choice label becomes feminine
   ("שלם כופר" → "שלמי כופר"), and a few phrases in labels and sub-texts follow. Text only: keys, odds and costs untouched.
   Outermost choice() wrapper (inserted last), Hebrew document only. */
{const femLbl06=1;
 const HE06=((document.getElementById('app')||{}).dir)==='rtl';
 const V06={'שלח':'שלחי','קבל':'קבלי','שלם':'שלמי','קנה':'קני','שכור':'שכרי','צא':'צאי','דרוש':'דרשי','תן':'תני','שלוף':'שלפי',
  'קרא':'קראי','הילחם':'הילחמי','בקש':'בקשי','ערוך':'ערכי','תרום':'תרמי','סרב':'סרבי','הגע':'הגיעי','ממן':'ממני','קח':'קחי',
  'הסר':'הסירי','הסתער':'הסתערי','התפלל':'התפללי','משוך':'משכי','דחוף':'דחפי','הקדם':'הקדימי','הצב':'הציבי','הגן':'הגני',
  'גרש':'גרשי','אחוז':'אחזי','שמור':'שמרי','הודה':'הודי','רכז':'רכזי','השקע':'השקיעי','בחן':'בחני','חקור':'חקרי',
  'התעלם':'התעלמי','הצטרף':'הצטרפי','חשוף':'חשפי','הזמן':'הזמיני','מחל':'מחלי','הצע':'הציעי','עצור':'עצרי','חתום':'חתמי',
  'אסור':'אסרי','נשל':'נשלי','אתגר':'אתגרי','פנה':'פני','הקם':'הקימי','סמוך':'סמכי','התכונן':'התכונני','חפור':'חפרי',
  'שחק':'שחקי','בנה':'בני','רדוף':'רדפי','שחרר':'שחררי','חזור':'חזרי','סיים':'סיימי','הפעל':'הפעילי','בחר':'בחרי','בטל':'בטלי',
  'דכא':'דכאי','הוצא':'הוציאי','הורד':'הורידי','היכנס':'היכנסי','גייס':'גייסי','דחה':'דחי','התחמק':'התחמקי','השאר':'השאירי','לך':'לכי'};
 const P06=[['ולחם בו','ולחמי בו'],['ותקוף ראשון','ותקפי ראשונה'],['אני לא מאמין','אני לא מאמינה'],['אני מעדיף','אני מעדיפה'],
  ['אני סומך','אני סומכת'],['אני מסתדר','אני מסתדרת'],['אני מגן','אני מגינה'],['לא תדע מה','לא תדעי מה'],['אם תנצח,','אם תנצחי,'],
  ['אולי תמצא בוגד, אולי תאשים','אולי תמצאי בוגד, אולי תאשימי'],['אבל אתה נראה חלש','אבל את נראית חלשה'],
  ['נצח וההפיכה','נצחי וההפיכה'],['תתכונן ותחזור','תתכונני ותחזרי']];
 const lead06=()=>{try{return !!fLead04()}catch(e){return false}};
 const ph06=t=>{for(const[a,b]of P06)if(t.includes(a))t=t.split(a).join(b);return t};
 const lb06=t=>{if(typeof t!=='string'||!t)return t;t=ph06(t);if(/^קרא לי/.test(t))return t;const m=/^([״"]?)([א-ת]+)(:?)(?=[\s:.,]|$)/.exec(t);
  if(m&&V06[m[2]])t=m[1]+V06[m[2]]+m[3]+t.slice(m[0].length);return t};
 const sb06=t=>typeof t==='string'&&t?ph06(t):t;
 if(HE06){const o=choice;choice=function(html,opts){try{if(Array.isArray(opts)&&lead06()){const a=[...arguments];
   a[1]=opts.map(x=>x&&typeof x==='object'&&!Array.isArray(x)?(()=>{const y=Object.assign({},x);if('label' in x)y.label=lb06(x.label);if('sub' in x)y.sub=sb06(x.sub);return y})():x);return o.apply(this,a)}}catch(e){}
   return o.apply(this,arguments)}}
 if(false)window.__fl06={lb06,sb06};
}
/* ===== end femLbl06 ===== */
