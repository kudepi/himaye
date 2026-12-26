"""Cuts the licensed music for the game. Every piece is by Kevin MacLeod (incompetech.com), CC BY 4.0. Source mp3s go in the folder given as argument."""
import subprocess,sys,json,os
SRC=sys.argv[1]; OUT=os.path.join(os.path.dirname(__file__),'../../assets/music')
T={ # cue: (piece, from, to, loudness)
 'title':('Night Vigil',0,206,-19),'undercap':('Magic Forest',0,256,-20),'soak':('Myst on the Moor',0,226,-19.5),'nave':('Halls of the Undead',10,214,-20),
 'lowtide':('Lost Frontier',0,258,-20),'carried':('Darkest Child',0,236,-20),'hand':('Oppressive Gloom',0,195,-18.5),
 'hub1':('Midnight Tale',0,151,-20),'hub2':('Teller of the Tales',0,203,-20),'hub3':('Heavy Heart',0,285,-20),'hub4':('Suonatore di Liuto',0,137,-21),
 'fight':('Clash Defiant',0,184,-16),'fight2':('Death and Axes',0,160,-16),'boss1':('Wretched Destroyer',0,196,-15.5),'boss2':('Final Count',0,194,-15.5),'provost':('Grim Idol',0,216,-15.5),'boss3':('Final Battle of the Dark Wizards',26,269,-15.5),
 'nursery':('Come Play with Me',0,130,-20),'cope':('Lost Time',0,214,-20),'morning':('Eternal Hope',74,283,-19),'credits':('Skye Cuillin',0,185,-19),'hollow':('Hidden Past',0,184,-19.5),'waltz':('Frost Waltz',0,130,-20),'chase':('Darkling',0,160,-15.5)}
for cue in (sys.argv[2:] or T):
    n,a,b,l=T[cue]; f=os.path.join(SRC,n.replace(' ','_')+'.mp3'); cut=['-ss',str(a),'-t',str(b-a),'-i',f]
    j=subprocess.run(['ffmpeg','-hide_banner',*cut,'-af',f'loudnorm=I={l}:TP=-1.5:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; m=json.loads(j[j.rindex('{'):j.rindex('}')+1])
    gain=min(l-float(m['input_i']),-1.0-float(m['input_tp'])+3.0); af=f'volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,afade=t=in:d={.05 if a==0 else 1.5},afade=t=out:st={b-a-2.5}:d=2.5'
    subprocess.run(['ffmpeg','-v','error','-y',*cut,'-af',af,'-ar','44100','-ac','2','-c:a','libmp3lame','-abr','1','-b:a','112k','-map_metadata','-1','-metadata',f'title={n}','-metadata','artist=Kevin MacLeod (incompetech.com)','-metadata','copyright=CC BY 4.0',os.path.join(OUT,cue+'.mp3')],check=True)
    print(cue,n,'%.0fs'%(b-a),'in %s LUFS gain %.1f'%(m['input_i'],gain),os.path.getsize(os.path.join(OUT,cue+'.mp3'))//1024,'KB',flush=True)
