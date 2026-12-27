// Speakers. model: which rig sits for the portrait; h: head height; d: camera distance; v: voice pitch
export const WHO={
  Latch:{name:'Latch',model:'latch',h:1.78,d:1.55,v:.72,col:'#ffb765'}, Tuppence:{name:'Tuppence',model:'tuppence',h:.95,d:.98,v:1.7,col:'#ffd9b0'},
  brack:{name:'Widow Brack',model:'brack',h:1.45,d:1.2,v:1.15,col:'#e9b7c0'}, grosgrain:{name:'Grosgrain',model:'grosgrain',h:1.14,d:1.9,v:.5,col:'#c9d27a'},
  reed:{name:'A reedman',model:'skel',ext:['x_strawhat','x_strawcape'],h:1.68,d:1.25,v:.7,col:'#d9e39a'},
  moire:{name:'Moire',model:'moire',h:1.2,d:2.1,v:.6,col:'#8fd6d0'},
  eldperch:{name:'Elder Perch',model:'skel',ext:['x_souwester','x_oilcoat','x_jumper'],h:1.68,d:1.15,v:.85,col:'#ffe08a'}, yngperch:{name:'Younger Perch',model:'skel',ext:['x_strawhat','x_jumper'],h:1.68,d:1.25,v:1.05,col:'#bcd0ff'},
  snib:{name:'Snib',model:'snib',h:1.03,d:1.05,v:1.45,col:'#a5e07a'}, dunmore:{name:'Sir Dunmore',model:'dunmore',ext:['x_scarf'],h:1.86,d:1.3,v:.62,col:'#c8d2ee'},
  olm:{name:'Magister Olm',model:'olm',h:1.82,d:1.5,v:.8,col:'#c8a2ff'}, ledger:{name:'Brother Ledger',model:'ledger',h:1.8,d:1.2,v:.9,col:'#ffcf9a'},
  provost:{name:'The Provost',model:'proctor',ext:['x_crown'],h:1.95,d:1.5,v:.45,col:'#ff9a7a'}, cope:{name:'Mother Cope',model:'matron',h:4.35,d:2.7,v:.68,col:'#d6c6ff'},
  marian:{name:'Marian',model:'matron',h:4.35,d:2.7,v:.8,col:'#d6c6ff'}, king:{name:'The King of the Fair',model:'redcap',ext:['x_burner','x_cape'],h:1.06,d:1.35,v:1.2,col:'#ffd36a'}, redcap:{name:'A redcap',model:'redcap',h:.98,d:1.2,v:1.35,col:'#ff9a7a'}, barker:{name:'The barker',model:'redcap',h:.98,d:1.2,v:1.5,tint:0xffe0b0,col:'#ffc07a'}, gourd:{name:'Lord Gourd',v:.5,col:'#ffa040'}, abbot:{name:'The Abbot',model:'abbot',h:1.95,d:1.7,v:.9,col:'#ff9ad0'}, bouncer:{name:'The man on the door',model:'skel',ext:['x_scarf'],h:1.68,d:1.15,v:.55,col:'#cfd8ff'}, mrbrack:{name:'Somebody very large',v:.32,col:'#e8c39a'}, lil:{name:'The little man',px:1,v:1.9,col:'#8dffb0'}, lord:{name:'The old lord',model:'dunmore',ext:['x_scarf'],tint:0x9adfff,h:1.86,d:1.4,v:.55,col:'#a8f0ff'}, hart:{name:'The keeper of the well',model:'hart',h:2.4,d:1.9,v:.42,col:'#9ad0ff'}, penny:{name:'Penny',v:1.85,col:'#ffe9a8'}, voice:{name:'Something in the stone',v:.8,col:'#a8c8ff'}, weather:{name:'The Weather',model:'olm',tint:0xb8c8ff,h:1.82,d:1.9,v:.3,col:'#c9d2ff'}, sun:{name:'Marigold',model:'sunface',h:.35,d:6.2,v:.62,col:'#ffc24a'},
  door:{name:'The Door',v:.4,col:'#d8b48a'}, note:{name:'',v:0,col:'#e9dcc0'}, kids:{name:'Somebody small',v:1.9,col:'#ffd9b0'}, seven:{name:'All seven',v:1.9,col:'#ffd9b0'},
  ...Object.fromEntries([['Biscuit','colander',0xffd0d0,'#ffc9c0'],['Moll','crown',0xd0e0ff,'#c9dcff'],['George','bucket',0xe8ffd0,'#d9f5b8'],['Pip','teapot',0xfff0c0,'#fff0c0'],['Nan','flowerpot',0xffd8f0,'#ffcdee'],['Wick','cone',0xd8f4ff,'#c8f0ff'],['quiet','shade',0xf4e8ff,'#e9d9ff']].map(([k,h,tint,col],i)=>[k,{name:k==='quiet'?'The quiet one':k,model:'tuppence',ext:['x_'+h],tint,h:.95,d:.98,v:1.55+i*.09,col}])) };
// Three things in every chapter that somebody small left behind.
export const KEEPS={
  mitten:['A left mitten','Red wool, darned at the thumb by someone who could not darn. It has been out here long enough for a snail to have opinions about it.'],
  slate:['A school slate','“I will not go up the hill. I will not go up the hill. I will not go up the.”'],
  tooth:['A tooth in a twist of paper','Labelled FOR THE FAIRY, then crossed out, then labelled FOR WHOEVER.'],
  reedboat:['A reed boat','Room for one passenger, if the passenger is a beetle. There is a beetle. He looks settled.'],
  whistle:['A tin whistle','It only plays the one note, and the note is flat. Someone loved it anyway. You can see where the paint wore off under two fingers.'],
  hook:['A fish hook on a ribbon','A lucky charm, or a warning. The Perches both say it is theirs. Neither of them has hands that could tie the ribbon.'],
  hymnal:['A hymnal, hollowed out','Someone cut the middle from every page to hide a biscuit. The biscuit is still there. So is the bite.'],
  button:['A coat button','Brass, with an anchor. It was in the collection plate. It is the only thing in the collection plate.'],
  list:['A list of names','Eleven names in a child’s hand, ten of them ticked. The last one just says ME.'],
  cup:['The smallest cup','Kept upside down, so the dust would not get in. There is no dust in it. There is a great deal of dust on everything else.'],
  tally:['A tally of mornings','Pencil on slate. One stroke for each sunrise she saw, tied in bundles of five. The last bundle is still waiting for its fifth.'],
  boot:['One small boot','The left one. The lace is done up in a double bow, the way it is done by somebody who loves you and is in a hurry.'],
  shell:['A shell with a voice in it','Hold it up and it says “Mind the step.” It says it in your voice. You have never been here before.'],
  kite:['The tail of a kite','No kite. The string goes up for quite a way before it stops being there.'],
  lens:['Half a pair of spectacles','Whoever owned these walked down a stair with no rail seeing exactly half of it.'],
  thimble:['A thimble helmet','Made for a mouse, or for a finger with enemies. There is a dent in it. It worked.'],
  crumbs:['A trail of crumbs, collected','Somebody left them to find the way back. Somebody else picked them all up and folded them in a cloth, neatly, so the floor would be clean.'],
  drawing:['A drawing of a man with a lamp','The man has no face, because she couldn’t remember it. She has drawn the lamp very carefully.'],
  key:['A key that fits nothing','Worn smooth. It has been tried in every door in the House, by somebody patient, at night.'],
  blanket:['A corner of blue blanket','Hemmed in white thread. You know the stitch. You know who taught it to her.'],
  token:['A ride token','Good for one go on the snails. Somebody has been saving it for when they are taller.'],
  coconut:['Half a coconut','Won, eaten, and kept as a hat. It has a chinstrap.'],
  fish2:['A bag with no goldfish in it','There is a note. “Gone to look for a bigger bag.”'],
  fly:['A fishing fly','Tied out of a feather and a bit of somebody’s cardigan. It has never caught anything except the cardigan.'],
  licence:['A fishing licence','For two. It expired forty years ago. So did they.'],
  egg:['A pickled egg','Best before a date you would have to work out on your fingers. It glows, very slightly.'],
  needle:['A needle, threaded','Red cotton, about six inches of it. Somebody was in the middle of something.'],
  ticket:['A dance ticket','Admit two. The Assembly Rooms, a Saturday. On the back, in pencil: “wear the green.”'],
  sugar:['A sugar lump with teeth marks','Two sets. One of them is a horse. The other one is about six years old and thought nobody was looking.'],
  earplug:['One earplug','Beeswax. The other one is presumably still in.'],
  setlist:['A list of songs','Forty of them, all crossed out. At the bottom, very small: “something slow?”'],
  ear:['A pressed flower','It was inside a hymn book, under a pew, in the only quiet room. Somebody comes in here sometimes to look at it.'],
  score:['A number','041200. It was lying about. The little man says it is what you get instead of dinner.'],
  heart:['Half a heart','Red, square, still going. He says you find them in pots.'],
  door8:['A door, very small','It is four squares wide. Behind it there is another one, and he has never had the nerve.'],
  penny:['A penny','One side is a crown. The other side has been rubbed until it is only warm.'] };
// On the pegs in the Late House: [id, name, what she says about it, from which chapter on]
export const HATS=[['pan','The saucepan','It’s a helmet. I’ve told you.',0],['colander','The colander','It’s got holes in, so I can think.',1],['bucket','The bucket','I can hear the sea. No. That’s me.',3],['teapot','The teapot','Don’t tip me up. I’m full.',5],['cone','A Snuffer’s hat','He dropped it. He can come and ask for it.',5],['flowerpot','The flowerpot','It’s still alive, so I have to walk nicely.',9],['crown','The paper crown','You don’t have to bow. You can if you want to.',9],['shade','The lampshade','The quiet one lent it to me. She told me to mind the bobbles.',11]];
// The ledger: [title, what it was, progress, how many]
export const DEEDS={
  lit:['A lit road','Light forty lamps.',s=>s.lamps||0,40],
  edge:['Not today','Catch fifteen blows on the very edge of the ward.',s=>s.perf||0,15],
  sofa:['A full sofa','Everyone you could take in, taken in.',s=>s.strays.length,5],
  pockets:['Somebody’s pockets','Find every keepsake.',s=>s.keeps.length,21],
  knees:['That tree’s got knees','See off the Bittern.'],
  flock:['The flock goes home','Stop the Bellwether ringing.'],
  nail:['Four clear nights','Take the key from the Provost.'],
  dry:['In by dark','Beat the Bittern, the Bellwether or the Provost without being touched.'],
  hop:['Left left, right right','Follow her footprints to the stone.'],
  feet:['Slow feet','Pass five sleepers and wake none of them.'],
  behind:['Don’t look at it','Light three lamps with the dark behind you.'],
  rope:['Nobody let go','Walk seven children out of the House.'],
  open:['Let go','Turn the winch.'],
  shut:['Hold on','Do not turn the winch.'],
  whole:['The lamp never went out','Go from the first lamp to the winch without falling once.'],
  cruel:['Unkind nights','Turn the winch on the hardest setting.'],
  long:['The Long Night','Last ten waves.',s=>s.best||0,10],
  photo:['Hold still','Take a picture.'],
  hats:['A hat for all weathers','Try on everything that has ever hung on the pegs.',s=>(s.hats||[]).length,7] };
export const UPS=[ {id:'glass',name:'Thicker glass',desc:['Wider ward. Costs less oil to hold.']},{id:'arm',name:'A steadier arm',desc:['The pole hits harder.']},{id:'wick',name:'Longer wick',desc:['Flames burn hotter and hold longer.']},{id:'coat',name:'Mend the coat',desc:['You can take more of a beating.']},{id:'flask',name:'Bigger flask',desc:['Carry more oil.']} ];
export const COST=[16,34,58];
export const TIPS=['Raise the ward just as the blow lands. It hurts them more than it helps you, which is saying something.','Snuffers want her, not you. Hit the one that has her and he will drop her.','A lamp you light stays lit. Fight near it and your oil comes back.','Proctors are all front. Get round the back, or make them miss.','Drips are only cold. They are still going to burn you.','She will stand behind you if you let her. Let her.','Three hits. The third one means it.','Rime first, then the pole. Frozen things break.','Tallow buys nothing in the dark. Spend it at a waylamp.','If you cannot see it and it is breathing, use the violet.'];
export const FAILS={rope:['Somebody let go.','They were very gentle about it. They always are.'],down:['The lamp went out.','You were still holding it.'],taken:['They took her back to the House.','She kept her helmet on the whole way.'],dark:['The dark had you both.','It was very polite about it.'],fell:['It was further down than it looked.','']};
