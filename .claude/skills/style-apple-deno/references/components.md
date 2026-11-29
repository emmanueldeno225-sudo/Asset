# Composants du style Apple (code)

Extraits de `demos/deno-tiktok-apple/index.html`, la vidéo validée. Tout est fonction pure du
temps `t` (secondes). Le starter (`assets/starter.html`) contient déjà les sections 1, 2, 3 et 9.

Sommaire : 1. Outils · 2. Caméra pré-calculée · 3. Curseur et ondes · 4. Ouverture d'app ·
5. Page qui pousse · 6. Élément partagé · 7. Dynamic Island · 8. Paroles Apple Music ·
9. Texte qui sort du flou · 10. Bouton qui s'enfonce et change d'état · 11. Clavier iOS · 12. Sortie 3D

## 1. Outils

```js
function spring(t, w = 14, z = 0.82) { if (t <= 0) return 0; if (z >= 1) return 1 - Math.exp(-w * t) * (1 + w * t);
  const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t)); }
const SP = (t, t0, resp = 0.4, damp = 1) => spring(t - t0, 2 * Math.PI / resp, damp);   // Apple : response + damping
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => (x = clamp(x), x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeOut = x => (x = clamp(x), 1 - Math.pow(1 - x, 3)), easeIn = x => (x = clamp(x), x * x * x);
const lerp = (a, b, k) => a + (b - a) * k, seg = (t, a, b) => clamp((t - a) / (b - a));
const bell = (t, a, b, c, d) => ease(seg(t, a, b)) * (1 - ease(seg(t, c, d)));   // monte a→b, redescend c→d
const kf = keys => t => { /* [[t, v, easeFn?], ...] → valeur interpolée */ };
const mixc = (c1, c2, k) => /* mélange de deux couleurs #RRGGBB */;
const K = 780 / 1080, SX = 150, SY = 115;            // écran de l'iPhone dans le monde
const W = (x, y) => [SX + x * K, SY + y * K];       // coordonnées de l'app (1080×2340) → monde
```

## 2. Caméra pré-calculée qui suit le curseur

Cibles `[t, cx, cy, zoom]` en coordonnées monde, posées là où le curseur va. Puis un ressort
critique par axe (X, Y, zoom en log) intégré une fois à 240 Hz : la caméra « suit » avec un léger
retard, comme une vraie opératrice.

```js
const fx = kf(Z.map(z => [z[0], z[1]])), fy = kf(Z.map(z => [z[0], z[2]])), fz = kf(Z.map(z => [z[0], Math.log(z[3])]));
const dt = 1 / 240, N = Math.ceil(DUR / dt) + 2, w = 2 * Math.PI / 0.38;
let x = fx(0), y = fy(0), z = fz(0), vx = 0, vy = 0, vz = 0; const ax = [], ay = [], az = [];
for (let i = 0; i < N; i++) { const t = i * dt; ax[i] = x; ay[i] = y; az[i] = z;
  vx += (w * w * (fx(t) - x) - 2 * w * vx) * dt; vy += (w * w * (fy(t) - y) - 2 * w * vy) * dt; vz += (w * w * (fz(t) - z) - 2 * w * vz) * dt;
  x += vx * dt; y += vy * dt; z += vz * dt; }
// seek : interpole ax/ay/az à t, puis
world.style.transform = `translate(540px,960px) scale(${zoom}) translate(${-cx}px,${-cy}px)`;
```

Pour une lecture qui suit le curseur (bio, liste), ajoute aux cibles caméra les mêmes points
que le curseur, avec un zoom fixe (1,9–2,0).

## 3. Curseur et ondes

```js
const PRESSES = [[2.10, 2.22], [3.50, 3.58]];       // [appui, relâche]
let press = 0; PRESSES.forEach(([a, b]) => { if (t >= a && t < b) press = easeOut(seg(t, a, a + 0.04));
  else if (t >= b && t < b + 0.3) press = 1 - SP(t, b, 0.22, 1); });
cursor.style.transform = `translate(${x - 5}px,${y - 5}px) scale(${1 - 0.18 * press})`;
// onde : à partir de l'appui, 0,5 s, échelle 0,2 → 1,2 (easeOut), opacité 0,9 → 0
```
Visibilité : fondus de 0,15 s ; caché pendant la saisie et l'ouverture d'app.

## 4. Ouverture d'app (icône → iPhone)

```js
const p = SP(t, T_OPEN, 0.55, 0.9), s0 = 300 / 816 * 0.93;        // 300 = taille de l'icône, 816 = largeur de l'iPhone
const sc = lerp(s0, 1, p), iv = Math.max(0, lerp(454, 0, p)), r = lerp(66 / s0, 124, clamp(p));
phone.style.transform = `scale(${sc})`;                          // transform-origin au centre de l'iPhone
phone.style.clipPath = p < 0.999 ? `inset(${iv}px 0px ${iv}px 0px round ${r}px)` : 'none';
// écran de lancement : noir + le même logo ; taille dans l'app = taille écran de l'icône / (K * s0),
// puis réduite vers ~330 px pendant l'ouverture. L'icône extérieure disparaît en 0,1 s.
```
Avant `T_OPEN`, l'iPhone et son ombre sont en `display: none`.

## 5. Page qui pousse (iOS)

```js
const p = SP(t, T_PUSH, 0.42, 1);
oldPage.style.transform = `translateX(${-324 * p}px)`; oldDim.style.opacity = 0.35 * p;
newPage.style.transform = `translateX(${1080 * (1 - p)}px)`;
```
Barre d'état : bascule blanc/noir à `T_PUSH + 0,2` selon le fond de la nouvelle page.

## 6. Élément partagé (l'avatar vole)

```js
const f = SP(t, T_PUSH, 0.48, 1);   // de la ligne de résultat vers l'avatar du profil
const d = lerp(170, 250, f), x = lerp(x0, x1, f), y = lerp(y0, y1, f) - Math.sin(Math.PI * f) * 70;   // arc
// la copie volante n'est visible que pendant le vol ; l'original du profil apparaît à f ≈ 0,98
```

## 7. Dynamic Island

```js
const e = Math.max(0, SP(t, T_OPEN_I, 0.5, 0.78) - SP(t, T_CLOSE_I, 0.42, 1));
const iw = lerp(330, 1000, e), ih = lerp(92, 190, e);
island.style.left = (540 - iw / 2) + 'px'; island.style.width = iw + 'px'; island.style.height = ih + 'px';
island.style.borderRadius = lerp(46, 72, e) + 'px'; island.style.top = lerp(30, 24, e) + 'px';
const c = clamp((e - 0.55) / 0.4);                      // contenu (avatar, texte, coche verte #34C759)
inner.style.opacity = c; inner.style.transform = `translate(${(iw - 1000) / 2}px,${(ih - 190) / 2}px) scale(${lerp(.85, 1, c)})`;
```

## 8. Lecture « paroles Apple Music »

```js
const F = ease(seg(t, A - 0.15, A + 0.05)) * (1 - ease(seg(t, B - 0.1, B + 0.15)));     // mode lecture actif
lines.forEach((el, i) => { const a = bell(t, s[i] - .15, s[i] + .05, e[i] + .02, e[i] + .2);
  el.style.opacity = lerp(1, 0.2 + 0.8 * a, F); el.style.filter = `blur(${(1 - a) * F * 1.6}px)`; });
```
Le curseur parcourt chaque ligne de gauche à droite pendant qu'elle est active ; positions mesurées
avec `span.getClientRects()` ramenées à l'échelle de `#ui`.

## 9. Texte qui sort du flou

```js
const a = SP(t, start_i, 0.55, 1), out = easeIn(seg(t, tOut, tOut + 0.26));
el.style.opacity = clamp(a * 1.4) * (1 - out);
el.style.filter = `blur(${(1 - a) * 18 + out * 14}px)`;
el.style.transform = `translateY(${(1 - a) * 36 - out * 20}px) scale(${lerp(.94, 1, a) - out * .06})`;
```

## 10. Bouton qui s'enfonce et change d'état

```js
let s = 1; if (t >= DOWN && t < UP) s = 1 - 0.045 * easeOut(seg(t, DOWN, DOWN + 0.05));
else if (t >= UP) s = 0.955 + 0.045 * spring(t - UP, 22, 0.55);
const m = SP(t, UP, 0.32, 1);
btn.style.background = mixc('#FE2C55', '#F1F1F2', m);           // rouge → gris
labelA.style.opacity = 1 - m; labelA.style.filter = `blur(${m * 8}px)`;      // « Suivre »
labelB.style.opacity = m;     labelB.style.filter = `blur(${(1 - m) * 8}px)`; // « Suivi ✓ » (coche tracée en stroke-dashoffset)
```

## 11. Clavier iOS AZERTY

Touches 96×128 px, rayon 14, ombre `0 3px 0 rgba(0,0,0,.28)`, fond clavier `#D3D5DB`, touches
de fonction `#ADB1BB`, touche « rechercher » `#0A84FF`. Rangées : `azertyuiop` / `qsdfghjklm` /
⇧ `wxcvbn'` ⌫ / 123 🙂 espace rechercher. Une bulle 150×240 au-dessus de la touche pendant 0,14 s
à chaque frappe. Majuscule auto avant la première lettre (touches en capitales), Maj avant une
capitale. Rythme humain irrégulier (0,16–0,22 s). Monte avec `SP(t, t0, 0.42, 1)`.

## 12. Sortie 3D (fin)

```js
const o = SP(t, T_OUT, 0.75, 0.9), fl = Math.sin((t - T_OUT - 1) * 1.7) * 7 * seg(t, T_OUT + .8, T_OUT + 1.4);
phone.style.transform = `translateY(${lerp(0, -340, o) + fl}px) rotateX(${lerp(0, 17, o)}deg) rotateY(${lerp(0, -13, o)}deg) rotateZ(${lerp(0, 1.5, o)}deg) scale(${lerp(1, .57, o)})`;
// parent avec perspective: 2600px ; perspective-origin au centre de la scène
```
