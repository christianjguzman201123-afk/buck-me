# Turns index.html (the Claude version) into ../index.html (the standalone, installable website).
import os
HERE=os.path.dirname(os.path.abspath(__file__))
s=open(HERE+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
r('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="theme-color" content="#5a1fc4">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Buck Me">
<meta name="apple-mobile-web-app-status-bar-style" content="default">''')
r('/* motion */','''@media(max-width:559px){header{padding-top:calc(8px + env(safe-area-inset-top))}main{padding-bottom:calc(14px + env(safe-area-inset-bottom))}.sv,.pg0,.faqp,.foot{margin-bottom:calc(-14px - env(safe-area-inset-bottom))}.sv .foot,.pg0 .foot{margin-bottom:0}.faqp{padding-top:calc(22px + env(safe-area-inset-top));padding-bottom:calc(18px + env(safe-area-inset-bottom))}dialog form{padding-bottom:calc(20px + env(safe-area-inset-bottom))}}
/* motion */''')
r("off:'Online mode needs you to open this page signed in to Claude.'","off:\"Online mode isn't set up on this website yet. Everything else works.\"")
i=s.index('const invite=`');j=s.index('`;',i)+2
s=s[:i]+"const invite='';"+s[j:]
r('}</script></body>',"if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});\n}</script></body>")
open(HERE+'/../index.html','w').write(s)
