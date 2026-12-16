# Anatomi favicon

The favicon is the mark alone, the two cards of the logo, with nothing redrawn. It is Ink on a light browser frame and White on a dark one. Do not edit these files by hand.

| File | What it is | Where it is used |
|---|---|---|
| `favicon.svg` | The mark filling the square. Ink, and White when the browser is dark | Browser tabs, bookmarks and history, in browsers that read SVG icons |
| `favicon.ico` | 16, 32 and 48 px. The White mark on an Ink square | Browsers and tools that do not read the SVG |
| `apple-touch-icon.png` | 180 px. The White mark on an Ink square | An iPhone or iPad home screen |
| `icon-192.png`, `icon-512.png` | The same at 192 and 512 px. The 512 is the maskable icon too | The web manifest: installing the site, Android home screens |
| `site.webmanifest` | The name and the icons | Linked from the site's head |
| `head-tags.html` | The four lines for the site's head | Every page |

Copy the files to the root of the site and paste `head-tags.html` into the head. If they sit in a folder, change the paths in both `head-tags.html` and `site.webmanifest`.

- Keep `sizes="32x32"` on the ICO line. It makes a browser that reads the SVG pick the SVG.
- The raster icons have an Ink square because a raster file has one ink: a bare Ink mark disappears on a dark frame. White on Ink is 16.64:1 on any frame.
- In the ICO the mark's smallest circle fills 7/8 of the square. In the phone icons it fills 0.67 of the side, inside the central 0.80 a maskable icon keeps clear.
