# Reedshot

A VR hunting game for Meta Quest that also plays on phones and computers in the browser.

Play: https://blockstar21.github.io/reedshot/

## On a Meta Quest (Quest 1, 2, 3, 3S, Pro)
1. Open the Browser on the headset.
2. Type `blockstar21.github.io/reedshot` in the address bar and press Enter.
3. Press **Enter VR** on the title screen, then allow VR when the headset asks.
4. Optional: open the browser's menu and bookmark it, or add it to the home screen.

## Two-player
Host a hunt from the menu and share the 4-letter code or the invite link.
Online play connects players through the free public PeerJS server.

Icons, app manifest and link preview use Blake's Reedshot art in `img/`.

## Updating
The game is built in Claude. To update this site, replace `index.html` and the
`tex/` folder with the newest build, run
`python3 tools/add_site_head.py index.html` (adds the app manifest and link preview),
then push to `main`. GitHub Pages serves the
`main` branch, root folder.
