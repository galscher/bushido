/* ================= 道案内 clearer first steps =================
   The very first fight (the guided lesson) has no foe trait: no "hard to kill" bandit telling a new player to bring potions he
   cannot have yet. When the next chapter champion is behind a gate, the hub's "next step" names that gate and opens it,
   instead of sending the player to a fight that bounces him back. */
{const o=traitsFor;traitsFor=function(fd){try{if(S&&(S.progress||0)===0&&(S.wins||0)===0&&!(fd&&(fd.tier||fd.champ)))return[]}catch(e){}return o.apply(this,arguments)}}
