# Rising Edge Labs website

This is a one-page 3D site for an engineering consultancy that works across software, firmware, hardware design, AI setups and AI videos.

- **Look at it:** run `python3 -m http.server 8080` in this folder, then open http://localhost:8080
- **Edit it:** change the files in `src/`, then run `python3 src/build.py`. That rewrites `index.html`.
- **Test it:** `cd tests && npm install && npm test`
- **Before changing anything,** read `CLAUDE.md`. It has the brief, the decisions so far, how the 3D works, and what's left to do.

## Starting a Claude Code session

1. Unzip this folder.
2. Run `cd rising-edge-labs-site && git init && git add -A && git commit -m "Handoff from Claude Duet"`.
3. Run `claude`.

Claude Code reads `CLAUDE.md` by itself. A good first message is: "Read CLAUDE.md, open the site in a browser and check every layout and palette on desktop and phone sizes."
