# Galaxy Background (HTML/CSS/JS)

A plain-HTML/CSS/JS port of the original React `<Galaxy />` component.
It uses the same GLSL shaders and the `ogl` WebGL library (loaded from a CDN
as an ES module, so no build step or npm install is required).

## Files
- `index.html` – page markup, with a `#galaxy-container` div for the canvas
  and a sample content overlay
- `style.css` – full-page background styling
- `galaxy.js` – the WebGL logic (config, shaders, render loop, resize/mouse
  handling), ported from the component's `useEffect`

## How to run
Because this loads an ES module (`type="module"`) and fetches `ogl` from a
CDN, open it through a local web server rather than double-clicking the file
(the `file://` protocol blocks ES module imports in most browsers).

Any of these work from inside this folder:

```bash
# Python
python3 -m http.server 8000

# Node
npx serve .
```

Then open http://localhost:8000 in your browser.

## Customizing
Open `galaxy.js` and edit the `config` object near the top — it has the same
fields as the original component's props (`density`, `hueShift`,
`glowIntensity`, `saturation`, `mouseRepulsion`, `repulsionStrength`,
`twinkleIntensity`, `rotationSpeed`, `starSpeed`, `speed`, etc.).

To use the galaxy as a background behind your own content, keep
`#galaxy-container` as a `position: fixed` full-screen div and put your
content in a sibling element with a higher `z-index` (see `.content` in
`style.css` for an example).
