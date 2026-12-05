/* ===== 顔 the rival's own face (scout 2026-12-05) =====
   In the rival duel (CUR.plot==='rival') the foe is built from rivalDuelPlot's fd: name = the rival hero's name and look = a
   copy of HEROES[r.h].look (makeFighter spreads it), so portrait(E.look,E.name) matched no painting (artPorId keys by id, kmWho by
   the HEROES look object) and the HUD, the VS cut-in and the boss cut-in showed a crest medallion. Ask for the hero's own
   painting instead, exactly as the rival letter and ledger do (paintRivalCv). Display only. */
{const o=portrait;portrait=function(look,key){try{if(look&&key&&typeof CUR!=='undefined'&&CUR&&CUR.plot==='rival'&&typeof E!=='undefined'&&E&&look===E.look&&key===E.name&&!(S&&key===S.name)){const H=HEROES[RV().h];if(H&&(H.name===key||E.artId===H.id))return o.call(this,H.look,H.id)}}catch(e){}return o.apply(this,arguments)}}
/* ===== end 顔 ===== */
