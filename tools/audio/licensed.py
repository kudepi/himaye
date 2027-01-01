"""Cuts the licensed music for the game. Kevin MacLeod (incompetech.com) unless a fifth field says otherwise, all CC BY 4.0. Source mp3s go in the folder given as argument."""
import subprocess,sys,json,os
SRC=sys.argv[1]; OUT=os.path.join(os.path.dirname(__file__),'../../assets/music')
SB='Scott Buckley (www.scottbuckley.com.au)'
T={ # cue: (piece, from, to, loudness)
 'title':('Night Vigil',0,206,-19),'undercap':('Magic Forest',0,256,-20),'soak':('Myst on the Moor',0,226,-19.5),'nave':('Halls of the Undead',10,214,-20),
 'lowtide':('Lost Frontier',0,258,-20),'carried':('Darkest Child',0,236,-20),'hand':('Oppressive Gloom',0,195,-18.5),
 'hub1':('Midnight Tale',0,151,-20),'hub2':('Teller of the Tales',0,203,-20),'hub3':('Heavy Heart',0,285,-20),'hub4':('Suonatore di Liuto',0,137,-21),
 'fight':('Clash Defiant',0,184,-16),'fight2':('Death and Axes',0,160,-16),'boss1':('Wretched Destroyer',0,196,-15.5),'boss2':('Final Count',0,194,-15.5),'provost':('Grim Idol',0,216,-15.5),'boss3':('Final Battle of the Dark Wizards',26,269,-15.5),
 'nursery':('Come Play with Me',0,130,-20),'cope':('Lost Time',0,214,-20),'morning':('Eternal Hope',74,283,-19),'credits':('Skye Cuillin',0,185,-19),'hollow':('Hidden Past',0,184,-19.5),'waltz':('Frost Waltz',0,130,-20),'chase':('Darkling',0,160,-15.5),
 'hub5':('This House',0,176,-20),'hub6':('Water Lily',0,144,-20),'fair':('Folk Round',0,183,-19),'gourd':('One-eyed Maestro',0,117,-16),'pond':('Southern Gothic',0,147,-20),'fish':('River of Io',0,176,-16.5),'house':('Enchanted Valley',0,190,-20.5),'cat':('Marty Gots a Plan',0,168,-17.5),'waltz2':('Fairytale Waltz',0,99,-20.5),
 'crypt':('Crunk Knight',0,178,-17),'howl':('Ouroboros',0,161,-15.5),'glass':('8bit Dungeon Level',0,176,-19),'glassboss':('8bit Dungeon Boss',0,172,-17),'tall':('The Pyre',0,186,-20),'ball':('Danse of Questionable Tuning',0,126,-20),'porter':('The Descent',0,176,-16),'wood':('Virtutes Instrumenti',0,186,-20.5),'well':('Evening Fall (Harp)',0,145,-21),
 'river':('Ascending the Vale',0,186,-20),'palm':('Virtutes Vocis',0,186,-20),'weather':('Thunderbird',0,186,-19.5),'cock':('Obliteration',0,149,-15.5),'last':('Lightless Dawn',0,190,-20),'stand':('Black Vortex',0,169,-15.5),'rest':('At Rest',0,206,-20),
 'dock':('With the Sea',0,162,-21),'yester':('Aquarium',0,143,-20),'deep':('Shadowlands 1 - Horizon',0,218,-20.5),'tangle':('Malicious',0,205,-16),'lightdown':('Enchanted Journey',0,200,-20),
 'third':('The Path of the Goblin King',0,206,-20),'sheep':('Sheep May Safely Graze - BWV 208',0,196,-20.5),'teeth':('Scheming Weasel (faster version)',0,89,-17),'mail':('Dreamy Flashback',0,127,-20.5),'overtop':('Iron Horse - Distressed',0,120,-17),'engine':('Industrial Revolution',0,146,-16),'atlast':('Dreams Become Real',0,214,-20),
 'bedside':('ADragonsLullaby2023',0,168,-21,SB),'yard':('Midvinter',0,240,-20.5,SB),'till':('Frozen Star',0,221,-20.5),'snowtown':('Frost Waltz (Alternate)',0,136,-20),'coldsnap':('Unholy Knight',0,154,-16.5),'patrol':('Stormfront',0,190,-17),'downhill':('Mischief Maker',0,202,-17),
 'mere':('Moonlight Hall',0,198,-20),'hands':('Intrepid',0,150,-20),'spring':('Melodie Victoria',0,200,-21),'quarters':('The Snow Queen',0,220,-20),'drill':('Graveyard Shift',0,150,-18.5),'mess':('Overture',0,224,-21),'gallery':('Rites',0,126,-20),'firsts':('Winter Chimes',0,158,-21),'reach':('Crossing the Chasm',0,160,-16),
 'halo':('Magistar',0,192,-18.5),'winter':('Balefire',90,310,-16,SB),'whiteout':('All This',40,228,-16.5),'ease':('MemoriesOfStone',0,240,-20.5,SB),'firstlight':('The Parting',0,183,-20),'morrow':('Reawakening',0,212,-20.5)}
NAME={'ADragonsLullaby2023':'A Dragon’s Lullaby','MemoriesOfStone':'Memories of Stone'}
OLD='title undercap soak nave lowtide carried hand hub1 hub2 hub3 hub4 fight fight2 boss1 boss2 provost boss3 nursery cope morning credits hollow waltz chase'.split()
for cue in (sys.argv[2:] or T):
    n,a,b,l,*who=T[cue]; who=who[0] if who else 'Kevin MacLeod (incompetech.com)'; f=os.path.join(SRC,n.replace(' ','_')+'.mp3'); cut=['-ss',str(a),'-t',str(b-a),'-i',f]
    j=subprocess.run(['ffmpeg','-hide_banner',*cut,'-af',f'loudnorm=I={l}:TP=-1.5:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; m=json.loads(j[j.rindex('{'):j.rindex('}')+1])
    gain=min(l-float(m['input_i']),-1.0-float(m['input_tp'])+3.0); af=f'volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,afade=t=in:d={.05 if a==0 else 1.5},afade=t=out:st={b-a-2.5}:d=2.5'
    subprocess.run(['ffmpeg','-v','error','-y',*cut,'-af',af,'-ar','44100','-ac','2','-c:a','libmp3lame','-abr','1','-b:a','112k' if cue in OLD else '96k','-map_metadata','-1','-metadata',f'title={NAME.get(n,n)}','-metadata',f'artist={who}','-metadata','copyright=CC BY 4.0',os.path.join(OUT,cue+'.mp3')],check=True)
    print(cue,n,'%.0fs'%(b-a),'in %s LUFS gain %.1f'%(m['input_i'],gain),os.path.getsize(os.path.join(OUT,cue+'.mp3'))//1024,'KB',flush=True)
