import type { Register, ThemeSetArgs } from 'claude-code'

// A live Backdrop scene: a tilted spiral galaxy turning in its own plane, stars twinkling. While Claude works the core
// pulses, two rings leave it and a few shooting stars cross. No star moves, so it stays cheap.
//
// No `colors` in the set, so the app keeps its own palette over the scene.
// Windows must have Transparency effects on: with them off the app draws no scene at all.
const PLUGIN = 'galaxy-warp'
const SCENE = 'galaxy'
const LOOK = {
  backdrop: { scene: SCENE, glass: { blur: 2, tint: '#0a0716', opacity: 0.14 } },
  overrideColorScheme: 'dark',
} as unknown as ThemeSetArgs

const CX = 800
const CY = 450
const FLAT = 0.58
const TILT_DEG = -22
const TILT = (TILT_DEG * Math.PI) / 180
// galaxy size: big enough that the arms reach past the chat column into the margins
const G = 2.1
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


const sq = (lx: number, ly: number, s: number) => {
  const w = r1(s / G)

  return `M${r1(lx)} ${r1(ly)}h${w}v${w}h-${w}Z`
}

// stars: one path per color and twinkle phase
const twinkle = PALETTE.map(() => ['', '', ''])
stars.forEach((st, i) => {
  twinkle[st.ci]![i % 3] += sq(st.lx, st.ly, st.s)
})
let starMarkup = ''
PALETTE.forEach((color, ci) => {
  twinkle[ci]!.forEach((d, phase) => {
    if (d !== '') {
      starMarkup += `<path class="t${phase}" fill="${color}" d="${d}"/>`
    }
  })
})

let far = ''
for (let i = 0; i < 160; i++) {
  const s = r1(1 + rnd() * 1.6)
  far += `M${r1(rnd() * 1600)} ${r1(rnd() * 900)}h${s}v${s}h-${s}Z`
}

let glows = ''
for (let i = 0; i < 12; i++) {
  const r = 120 + rnd() * 330
  const a = 2.5 * Math.log(r / 24) + (i % 2) * Math.PI
  glows += `<circle cx="${r1(r * Math.cos(a))}" cy="${r1(r * Math.sin(a))}" r="${r1(70 + rnd() * 60)}" fill="url(#${i % 3 === 2 ? 'g-p' : 'g-b'})"/>`
}

// working effect: the core breathes faster, two soft rings leave it, a few shooting stars cross. No star is moved.
const STREAKS = [
  [-700, -250, 0], [-500, 150, 0.9], [-800, 330, 1.7], [-300, -380, 2.4], [-650, 20, 3.1], [-400, 260, 3.8],
]
const streaks = STREAKS.map(
  ([x, y, d]) => `<g transform="translate(${CX + x} ${CY + y}) rotate(18)"><rect class="ss" width="150" height="2.5" rx="1.2" fill="url(#g-s)" style="animation-delay:${d}s"/></g>`,
).join('')
const rings = `<circle class="rg" cx="${CX}" cy="${CY}" r="120" fill="none" stroke="#9db4ff" stroke-width="3"/><circle class="rg" style="animation-delay:1.6s" cx="${CX}" cy="${CY}" r="120" fill="none" stroke="#c9a6ff" stroke-width="3"/>`

const CSS = `
.t0{animation:tw 4s ease-in-out infinite alternate}
.t1{animation:tw 5.5s ease-in-out -2s infinite alternate}
.t2{animation:tw 7s ease-in-out -4s infinite alternate}
@keyframes tw{from{opacity:.4}to{opacity:1}}
.spin{animation:spin ${PERIOD}s linear infinite}
@keyframes spin{to{transform:rotate(-360deg)}}
.core{animation:pulse 7s ease-in-out infinite alternate}
@keyframes pulse{to{opacity:.72}}
.w .core{animation:pulse2 1.4s ease-in-out infinite alternate}
@keyframes pulse2{from{opacity:.8;transform:scale(1)}to{opacity:1;transform:scale(1.35)}}
.core{transform-box:fill-box;transform-origin:center}
.w .t0{animation-duration:1.2s}.w .t1{animation-duration:1.6s}.w .t2{animation-duration:2s}
.w .arms{animation:armglow 1.4s ease-in-out infinite alternate}
@keyframes armglow{from{opacity:.5}to{opacity:1}}
`

const DEFS = `<defs>
<radialGradient id="g-bg" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#140e34"/><stop offset="1" stop-color="#04030c"/></radialGradient>
<radialGradient id="g-halo"><stop offset="0" stop-color="#3a2f8f" stop-opacity=".45"/><stop offset=".6" stop-color="#22205e" stop-opacity=".18"/><stop offset="1" stop-color="#22205e" stop-opacity="0"/></radialGradient>
<radialGradient id="g-core"><stop offset="0" stop-color="#fff6e6"/><stop offset=".18" stop-color="#ffe2b0" stop-opacity=".85"/><stop offset=".5" stop-color="#ff9a6a" stop-opacity=".25"/><stop offset="1" stop-color="#ff7a5c" stop-opacity="0"/></radialGradient>
<radialGradient id="g-b"><stop offset="0" stop-color="#6a8bff" stop-opacity=".22"/><stop offset="1" stop-color="#6a8bff" stop-opacity="0"/></radialGradient>
<radialGradient id="g-p"><stop offset="0" stop-color="#c06bff" stop-opacity=".2"/><stop offset="1" stop-color="#c06bff" stop-opacity="0"/></radialGradient>
<linearGradient id="g-s"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#e8eeff"/></linearGradient>
</defs>`

// `seconds` is how long the disc has been turning: new markup starts its spin there, so nothing jumps
const build = (working: boolean, seconds: number) => {
  const delay = (seconds % PERIOD).toFixed(2)

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><style>${CSS}</style>${DEFS}<rect width="1600" height="900" fill="url(#g-bg)"/><path class="t1" fill="#dfe4ff" d="${far}"/><g class="${working ? 'w' : ''}"><g transform="${DISC}"><g class="spin" style="animation-delay:-${delay}s"><circle r="640" fill="url(#g-halo)"/><g class="arms">${glows}</g><circle class="core" r="210" fill="url(#g-core)"/>${starMarkup}</g></g></g></svg>`
}

export const register: Register = on => {
  let startedAt = 0
  let scene = build(false, 0)

  const secondsSince = (now: number) => (now - startedAt) / 1000

  on('session.start', async ($, e, next) => {
    startedAt = await $.clock.now()
    scene = build(false, 0)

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
    scene = build(true, secondsSince(await $.clock.now()))
    $.ui.invalidate('ui.render')

    return next(e)
  })

  on('turn.complete', async ($, e, next) => {
    scene = build(false, secondsSince(await $.clock.now()))
    $.ui.invalidate('ui.render')

    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.props.plugin !== PLUGIN || e.surface !== 'desktop') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg isInteractive alt="A spiral galaxy; its core pulses and shooting stars cross while Claude works" source={scene} />
  })
}
