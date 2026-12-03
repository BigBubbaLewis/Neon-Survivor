"""
Builds the iOS-app version of Neon Survivor from the main game file.

  Source : ../neon_survivor_apocalypse.html   (the original - keep upgrading this one)
  Output : ./neon_survivor.html               (drop this into your Xcode project)

Run from this folder:  python build_ios.py
Every upgrade to the original only needs this script re-run to update the iOS copy.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'neon_survivor_apocalypse.html')
OUT = os.path.join(HERE, 'neon_survivor.html')

s = open(SRC, encoding='utf-8').read()
problems = []

def R(old, new, required=True):
    """Replace every occurrence; complain if a required anchor has gone missing."""
    global s
    if old not in s:
        if required: problems.append(old[:80])
        return
    s = s.replace(old, new)

# ---- Wording: touch instead of keyboard ----
R('PRESS ANY KEY TO START', 'TAP TO START')
R('class="t-foot">KEYBOARD · MOUSE · CONTROLLER · TOUCH', 'class="t-foot">TOUCH · CONTROLLER')
R('class="t-foot">↑ ↓ NAVIGATE · ENTER SELECT · ESC TITLE', 'class="t-foot">')
R('MOVE WITH WASD · YOUR WEAPONS FIRE AUTOMATICALLY', 'DRAG ANYWHERE TO MOVE · YOUR WEAPON FIRES AUTOMATICALLY')
R('<span class="k">[ESC]</span>', '', required=False)
R('<span class="k">[ENTER]</span>', '', required=False)

# ---- Main menu: swap FULLSCREEN for EXIT GAME (closes the game screen in your app) ----
R('data-hub="fs"><span class="hi">⤢</span>FULLSCREEN</button>',
  'data-hub="exit" id="hubExit"><span class="hi">⏏</span>EXIT GAME</button>')
R("else if(a==='fs')toggleFS()",
  "else if(a==='fs')toggleFS();else if(a==='exit'){try{window.webkit.messageHandlers.neon.postMessage('exit')}catch(e){}}")

# ---- Controls card on the main menu: touch instructions instead of key bindings ----
R("const ch=$('ctrlHint');if(ch){", "const ch=$('ctrlHint');if(ch&&!ch.dataset.ios){")
R('<div class="hub-card controls" id="ctrlHint"></div>',
  '<div class="hub-card controls" id="ctrlHint" data-ios="1"><b style="color:#e8f1ff;letter-spacing:2px;font-size:10px">HOW TO PLAY</b><br>'
  'Drag anywhere to move. Your weapon fires automatically.<br>'
  'Tap DASH, PULSE and ULT to use abilities.<br>'
  'Weaken an elite, then touch it to hack it into a Synth.</div>')

# ---- iOS audio: WebAudio can be suspended after the app goes to the background ----
R("function restartRun(){",
  "document.addEventListener('touchend',()=>{try{A.init();if(A.ctx&&A.ctx.state!=='running')A.ctx.resume()}catch(e){}},{passive:true});\nfunction restartRun(){")

# ---- Cheat code for touch: tap the NEON SURVIVOR logo on the main menu 7 times quickly ----
R("function restartRun(){",
  "{let lt=0,ln=0;document.addEventListener('click',e=>{const L=e.target.closest&&e.target.closest('.hub-logo');if(!L)return;"
  "const now=performance.now();ln=now-lt<800?ln+1:1;lt=now;L.style.transform='scale(.96)';setTimeout(()=>L.style.transform='',90);"
  "if(ln>=7){ln=0;$('mtoast').classList.remove('on');activateCheats()}else if(ln>=4){sfx('click');mtoast((7-ln)+' MORE…','#ff79d6')}})}\n"
  "function restartRun(){")

R('Code: W W SPACE SPACE ENTER ENTER', 'Unlock: tap the logo on the main menu 7 times')

# ---- iOS polish: no text selection, no long-press menus, no rubber-band scrolling ----
R('</style>', '''html,body{overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;background:#05080f}
input,select{-webkit-user-select:auto;user-select:auto}
#fs,#fs2{display:none!important}
.hub-logo{touch-action:manipulation;transition:transform .09s;cursor:default}
</style>''')

# ---- Hide EXIT GAME when the page is opened outside the app (e.g. in a browser) ----
R('</body>', '''<script>(function(){var inApp=!!(window.webkit&&window.webkit.messageHandlers&&window.webkit.messageHandlers.neon);var b=document.getElementById('hubExit');if(b&&!inApp)b.classList.add('hidden');})();</script>
</body>''')

if problems:
    print('BUILD FAILED - these parts of the original changed and the script needs updating:')
    for p in problems: print('  -', p)
    sys.exit(1)

open(OUT, 'w', encoding='utf-8').write(s)
print('Built', OUT)
