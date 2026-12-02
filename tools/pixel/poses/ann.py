# hand annotations in half-res (grid) coords: hip pivot x,y ; neck y ; head x ; head half width ; legs x range ; legs start y
A = {
 'musashi':   dict(hx=75, hy=140, neck=52, headX=80, hw=50, legs=(5,140), legY=150),
 'kojiro':    dict(hx=150,hy=148, neck=55, headX=140,hw=30, legs=(15,245),legY=155),
 'tomoe':     dict(hx=135,hy=150, neck=48, headX=150,hw=25, legs=(15,245),legY=160),
 'benkei':    dict(hx=130,hy=175, neck=80, headX=138,hw=25, legs=(0,230), legY=185),
 'masamune':  dict(hx=150,hy=175, neck=78, headX=145,hw=62, legs=(5,220), legY=180),
 'tadakatsu': dict(hx=150,hy=175, neck=75, headX=135,hw=55, legs=(10,210),legY=185),
 'yoshitsune':dict(hx=130,hy=160, neck=45, headX=135,hw=30, legs=(10,240),legY=165),
 'yukimura':  dict(hx=150,hy=165, neck=50, headX=130,hw=35, legs=(10,210),legY=170),
 'ronin':     dict(hx=75, hy=145, neck=50, headX=80, hw=30, legs=(0,181), legY=150),
 'ronin2':    dict(hx=75, hy=140, neck=55, headX=75, hw=45, legs=(10,135),legY=150, rigid=[(112,128,192,222),(0,128,42,190)]),
 'guard':     dict(hx=95, hy=140, neck=60, headX=100,hw=55, legs=(5,190), legY=150),
 'kenshin':   dict(hx=125,hy=150, neck=58, headX=125,hw=30, legs=(20,215),legY=160),
 'shingen':   dict(hx=130,hy=150, neck=95, headX=140,hw=35, legs=(15,215),legY=160),
 'nobunaga':  dict(hx=120,hy=145, neck=60, headX=135,hw=30, legs=(30,215),legY=160),
 'oni_red':   dict(hx=140,hy=165, neck=100,headX=140,hw=60, legs=(20,230),legY=205),
 'oni_blue':  dict(hx=150,hy=150, neck=70, headX=150,hw=50, legs=(0,250),legY=205),
}
HEROES='musashi kojiro tomoe benkei masamune tadakatsu yoshitsune yukimura'.split()
FOES='ronin ronin2 guard kenshin shingen nobunaga oni_red oni_blue'.split()
