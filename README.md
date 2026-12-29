# buck-me

Buck Me is a play-money wallet app you can add to your home screen. No real money, no bank, no cards.

It is a fan project inspired by a fictional in-game app. It is not affiliated with or endorsed by Rockstar Games or Take-Two.

## Put it online

In this repository: **Settings → Pages → Deploy from a branch → `main`, `/ (root)` → Save**.

## Change it

Edit `source/index.html`, then run `python3 source/build_site.py` to rebuild the website's `index.html`. `node source/build_icons.js` redraws the icons (needs Playwright). Balances are saved in each visitor's own browser. Friends mode is off on the website because it needs a server.
