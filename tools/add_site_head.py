"""Adds the app manifest and link-preview tags (the game already has its icons) to index.html.
Run after copying a new build from Claude:  python3 tools/add_site_head.py index.html
Safe to run twice (it replaces its own block)."""
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
block = '''<!--site-head-->
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:title" content="Reedshot">
<meta property="og:description" content="VR hunting game. Play on Meta Quest, phone or computer.">
<meta property="og:image" content="https://blockstar21.github.io/reedshot/img/preview.jpg">
<meta property="og:url" content="https://blockstar21.github.io/reedshot/">
<meta name="twitter:card" content="summary_large_image">
<!--/site-head-->'''
s = re.sub(r'<!--site-head-->.*?<!--/site-head-->\n?', '', s, flags=re.S)
s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + block, 1)
assert '<!--site-head-->' in s, 'no <meta charset="utf-8"> found'
open(p, 'w', encoding='utf-8').write(s)
print('site head added')
