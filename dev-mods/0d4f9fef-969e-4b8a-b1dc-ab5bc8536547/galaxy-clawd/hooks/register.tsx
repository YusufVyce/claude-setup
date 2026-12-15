import type { Register, ThemeSetArgs } from 'claude-code'

// A live Backdrop scene: a tilted spiral galaxy turning in its own plane, stars twinkling. When a prompt is sent, a few
// hundred of its stars fly into Claw'd; when the reply ends they fly home. All motion is CSS inside the SVG, so the app
// animates it itself; the mod only swaps the markup at those moments, starting the spin where it had got to.
//
// No `colors` in the set, so the app keeps its own palette over the scene.
// Windows must have Transparency effects on: with them off the app draws no scene at all.
const PLUGIN = 'galaxy-clawd'
const SCENE = 'galaxy'
const LOOK = {
  backdrop: { scene: SCENE, glass: { blur: 5, tint: '#0a0716', opacity: 0.28 } },
  overrideColorScheme: 'dark',
} as unknown as ThemeSetArgs

const CX = 800
const CY = 450
const FLAT = 0.58
const TILT_DEG = -22
const TILT = (TILT_DEG * Math.PI) / 180
// galaxy size: big enough that the arms reach past the chat column into the margins
const G = 1.35
// one turn of the disc, in seconds; it turns against the winding of its arms, as real ones do
const PERIOD = 200
const FLY_S = 2.4
const SCALE = 1.5
const STEP = 14
const BLOCK = STEP * SCALE - 1.5
const DELAYS = 8

let seed = 11
const rnd = () => {
  seed = (seed + 0x6d2b79f5) | 0
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed)
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296
}
const gauss = () => (rnd() + rnd() + rnd() - 1.5) / 1.5
const r1 = (v: number) => Math.round(v * 10) / 10

// the disc's frame on screen: translate(CX CY) rotate(TILT) scale(G, G*FLAT)
const DISC = `translate(${CX} ${CY}) rotate(${TILT_DEG}) scale(${G} ${r1(G * FLAT * 1000) / 1000})`

// where a point of the disc shows on screen once the disc has turned by `deg` (negative: counter-clockwise)
const onScreen = (lx: number, ly: number, deg: number) => {
  const a = (deg * Math.PI) / 180
  const x = lx * Math.cos(a) - ly * Math.sin(a)
  const y = lx * Math.sin(a) + ly * Math.cos(a)

  return {
    x: CX + G * (x * Math.cos(TILT) - y * FLAT * Math.sin(TILT)),
    y: CY + G * (x * Math.sin(TILT) + y * FLAT * Math.cos(TILT)),
  }
}
const angleAt = (seconds: number) => -((seconds % PERIOD) / PERIOD) * 360

// warm bulge, white middle, blue and violet outskirts, a little pink
const PALETTE = ['#fff3d9', '#ffd9a0', '#ffffff', '#dfe8ff', '#a9c1ff', '#8aa5ff', '#b9a6ff', '#ff9ec7']

const pickColor = (r: number, inArm: boolean) => {
  const u = rnd()

  if (r < 110) {
    return u < 0.55 ? 0 : u < 0.8 ? 1 : 2
  }

  if (r < 260) {
    return u < 0.3 ? 2 : u < 0.55 ? 3 : u < 0.8 ? 4 : inArm && u > 0.96 ? 7 : 5
  }

  return u < 0.15 ? 3 : u < 0.5 ? 4 : u < 0.8 ? 5 : u < 0.96 ? 6 : 7
}

// stars in the disc's own coordinates
type Star = { lx: number; ly: number; ci: number; s: number }
const stars: Star[] = []
const addStar = (lx: number, ly: number, r: number, inArm: boolean) => {
  const u = rnd()
  stars.push({ lx, ly, ci: pickColor(r, inArm), s: u < 0.12 ? 3.6 : u < 0.45 ? 2.6 : 1.8 })
}

// two logarithmic arms, a diffuse disc, a dense bulge
for (let i = 0; i < 1500; i++) {
  const r = Math.min(30 - Math.log(rnd()) * 150, 540)
  const a = 2.5 * Math.log(r / 24) + (i % 2) * Math.PI + gauss() * (0.42 - r / 2400)
  addStar(r * Math.cos(a), r * Math.sin(a), r, true)
}
for (let i = 0; i < 500; i++) {
  const r = Math.min(-Math.log(rnd()) * 130, 560)
  const a = rnd() * Math.PI * 2
  addStar(r * Math.cos(a), r * Math.sin(a), r, false)
}
for (let i = 0; i < 250; i++) {
  addStar(gauss() * 70, gauss() * 70, 40, false)
}

// Claw'd in 400x400 pixel-art space: body, arms, four legs, two eyes
const RECTS = [
  [72, 90, 331, 275],
  [12, 152, 72, 215],
  [331, 152, 389, 215],
  [72, 275, 107, 343],
  [137, 275, 168, 343],
  [232, 275, 262, 343],
  [293, 275, 331, 343],
]
const EYES = [
  [105, 117, 143, 155],
  [259, 117, 297, 155],
]
const inside = (list: number[][], x: number, y: number) => list.some(r => x > r[0]! && x < r[2]! && y > r[1]! && y < r[3]!)

const targets: { x: number; y: number }[] = []
let eyes = ''

for (let y = 90; y < 343; y += STEP) {
  for (let x = 12; x < 389; x += STEP) {
    const px = r1(CX + (x - 200) * SCALE)
    const py = r1(CY + (y - 216) * SCALE)

    if (inside(EYES, x + STEP / 2, y + STEP / 2)) {
      eyes += `M${px} ${py}h${STEP * SCALE}v${STEP * SCALE}h-${STEP * SCALE}Z`
    } else if (inside(RECTS, x + STEP / 2, y + STEP / 2)) {
      targets.push({ x: px, y: py })
    }
  }
}
targets.sort((a, b) => a.x - b.x)

// the first stars, spread over both arms, are the ones that fly; paired with blocks left to right
const flyers = stars.slice(0, targets.length).sort((a, b) => onScreen(a.lx, a.ly, 0).x - onScreen(b.lx, b.ly, 0).x)
const still = stars.slice(targets.length)

// a star's square in disc units, so it shows about `s` points wide on screen
const sq = (lx: number, ly: number, s: number) => {
  const w = r1(s / G)

  return `M${r1(lx)} ${r1(ly)}h${w}v${w}h-${w}Z`
}

// still stars: one path per color and twinkle phase
const twinkle = PALETTE.map(() => ['', '', ''])
still.forEach((st, i) => {
  twinkle[st.ci]![i % 3] += sq(st.lx, st.ly, st.s)
})
let stillMarkup = ''
PALETTE.forEach((color, ci) => {
  twinkle[ci]!.forEach((d, phase) => {
    if (d !== '') {
      stillMarkup += `<path class="t${phase}" fill="${color}" d="${d}"/>`
    }
  })
})

const flyersAtHome = flyers.map(st => `<path fill="${PALETTE[st.ci]}" d="${sq(st.lx, st.ly, st.s)}"/>`).join('')

let far = ''
for (let i = 0; i < 160; i++) {
  const s = r1(1 + rnd() * 1.6)
  far += `M${r1(rnd() * 1600)} ${r1(rnd() * 900)}h${s}v${s}h-${s}Z`
}

// soft glow along the arms, in disc units: gradients with real transparency
let glows = ''
for (let i = 0; i < 12; i++) {
  const r = 120 + rnd() * 330
  const a = 2.5 * Math.log(r / 24) + (i % 2) * Math.PI
  glows += `<circle cx="${r1(r * Math.cos(a))}" cy="${r1(r * Math.sin(a))}" r="${r1(70 + rnd() * 60)}" fill="url(#${i % 3 === 2 ? 'g-p' : 'g-b'})"/>`
}

const CSS = `
.t0{animation:tw 4s ease-in-out infinite alternate}
.t1{animation:tw 5.5s ease-in-out -2s infinite alternate}
.t2{animation:tw 7s ease-in-out -4s infinite alternate}
@keyframes tw{from{opacity:.4}to{opacity:1}}
.spin{animation:spin ${PERIOD}s linear infinite}
@keyframes spin{to{transform:rotate(-360deg)}}
.core{animation:pulse 7s ease-in-out infinite alternate}
@keyframes pulse{to{opacity:.72}}
.f{width:${BLOCK}px;height:${BLOCK}px;transform-box:fill-box;transform-origin:center}
${PALETTE.map((c, i) => `.p${i}{fill:${c}}`).join('')}
.k .f{animation:go ${FLY_S}s cubic-bezier(.65,0,.25,1) both}
.b .f{animation:back ${FLY_S}s cubic-bezier(.65,0,.25,1) both}
@keyframes go{to{transform:none;fill:#f45e47}}
@keyframes back{from{transform:none;fill:#f45e47}}
${Array.from({ length: DELAYS - 1 }, (_, i) => `.d${i + 1}{animation-delay:${((i + 1) * 0.06).toFixed(2)}s}`).join('')}
.k .gal{animation:dim 1.6s ease both}
@keyframes dim{to{opacity:.35}}
.b .gal{animation:undim 2.2s ease both}
@keyframes undim{from{opacity:.35}}
.k .e{animation:eye .5s ease 2.7s both}
@keyframes eye{from{opacity:0}}
.k .c{animation:bob 3.5s ease-in-out 3.2s infinite alternate}
@keyframes bob{to{transform:translateY(-8px)}}
`

const DEFS = `<defs>
<radialGradient id="g-bg" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#140e34"/><stop offset="1" stop-color="#04030c"/></radialGradient>
<radialGradient id="g-halo"><stop offset="0" stop-color="#3a2f8f" stop-opacity=".45"/><stop offset=".6" stop-color="#22205e" stop-opacity=".18"/><stop offset="1" stop-color="#22205e" stop-opacity="0"/></radialGradient>
<radialGradient id="g-core"><stop offset="0" stop-color="#fff6e6"/><stop offset=".18" stop-color="#ffe2b0" stop-opacity=".85"/><stop offset=".5" stop-color="#ff9a6a" stop-opacity=".25"/><stop offset="1" stop-color="#ff7a5c" stop-opacity="0"/></radialGradient>
<radialGradient id="g-b"><stop offset="0" stop-color="#6a8bff" stop-opacity=".22"/><stop offset="1" stop-color="#6a8bff" stop-opacity="0"/></radialGradient>
<radialGradient id="g-p"><stop offset="0" stop-color="#c06bff" stop-opacity=".2"/><stop offset="1" stop-color="#c06bff" stop-opacity="0"/></radialGradient>
</defs>`

// Each flyer sits at its block of Claw'd, sent to its star by its transform attribute;
// the CSS animation runs that transform to none (the block) or from none (home again).
// `deg` is how far the disc has turned where the star is to be.
const flyersAt = (deg: number) =>
  flyers
    .map((st, i) => {
      const to = targets[i]!
      const p = onScreen(st.lx, st.ly, deg)
      const dx = r1(p.x + st.s / 2 - (to.x + BLOCK / 2))
      const dy = r1(p.y + st.s / 2 - (to.y + BLOCK / 2))
      const sc = Math.round((st.s / BLOCK) * 100) / 100

      return `<rect class="f d${i % DELAYS} p${st.ci}" x="${to.x}" y="${to.y}" transform="translate(${dx} ${dy}) scale(${sc})"/>`
    })
    .join('')

// `seconds` is how long the disc has been turning: the new markup starts its spin there, so nothing jumps
const build = (state: 'galaxy' | 'claw' | 'back', seconds: number) => {
  const delay = (seconds % PERIOD).toFixed(2)
  const disc = `<g transform="${DISC}"><g class="spin" style="animation-delay:-${delay}s">
<circle r="640" fill="url(#g-halo)"/>
${glows}
<circle class="core" r="210" fill="url(#g-core)"/>
${stillMarkup}${state === 'galaxy' ? flyersAtHome : ''}
</g></g>`
  let claw = ''

  if (state === 'claw') {
    claw = `<g class="c">${flyersAt(angleAt(seconds))}<path class="e" fill="#120c1e" d="${eyes}"/></g>`
  } else if (state === 'back') {
    // home is where the disc will have turned to when they land
    claw = `<g class="c">${flyersAt(angleAt(seconds + FLY_S + 0.4))}</g>`
  }
  const cls = state === 'claw' ? 'k' : state === 'back' ? 'b' : ''

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><style>${CSS}</style>${DEFS}<rect width="1600" height="900" fill="url(#g-bg)"/><path class="t1" fill="#dfe4ff" d="${far}"/><g class="${cls}"><g class="gal">${disc}</g>${claw}</g></svg>`
}

export const register: Register = on => {
  let startedAt = 0
  let scene = build('galaxy', 0)
  let timer: { cancel: () => void } | undefined

  const secondsSince = (now: number) => (now - startedAt) / 1000

  on('session.start', async ($, e, next) => {
    startedAt = await $.clock.now()
    scene = build('galaxy', 0)

    try {
      const set = await $.theme.set(LOOK)

      if (!set.isDrawn) {
        $.ui.toast(`galaxy: not drawn: ${set.reason}`)
      }
    } catch (error) {
      $.ui.toast(`galaxy: ${String(error)}`)
    }

    return next(e)
  })

  on('prompt.submit', async ($, e, next) => {
    timer?.cancel()
    scene = build('claw', secondsSince(await $.clock.now()))
    $.ui.invalidate('ui.render')

    return next(e)
  })

  on('turn.complete', async ($, e, next) => {
    timer?.cancel()
    const now = await $.clock.now()
    scene = build('back', secondsSince(now))
    $.ui.invalidate('ui.render')
    timer = $.clock.after(3000, () => {
      scene = build('galaxy', secondsSince(now) + 3)
      $.ui.invalidate('ui.render')
    })

    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.props.plugin !== PLUGIN || e.surface !== 'desktop') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg isInteractive alt="A spiral galaxy whose stars gather into a small crab while Claude works" source={scene} />
  })
}
