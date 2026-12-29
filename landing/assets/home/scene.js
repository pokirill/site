// Небо Кубыша: 15 золотых монет это 15 дней от получки до получки, впереди видны цели.
// Кубыш едет на облаке вслед за прокруткой. Маскот это готовые картинки из приложения, посаженные в 3D с объемом.
import * as T from "./three.module.min.js?v=20261229b";
import POSES from "./mascot.js?v=20261229b";
import CLOUDS from "./clouds.js?v=20261229b";

const DAYS = 15, STEP = 3.0;
const { sin, cos, PI, min, max, abs, exp } = Math;
const clamp = (x, a = 0, b = 1) => min(b, max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (t) => t * t * (3 - 2 * t);
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
/* Дорога из дней уходит вперед и немного вверх */
const path = (d, o = V()) => o.set(0.42 * d + 1.5 * sin(d * 0.55), 0.2 * d, -d * STEP);

/* ---------- Время суток: всегда светло ---------- */
const SKY = [
  // [зенит, середина, горизонт, сияние впереди, облако на свету, облако в тени, свет, сила света, сила неба]
  ["#2f9fe0", "#8fd6f3", "#fff1d2", "#fff6da", "#ffffff", "#a9d3ee", "#fff3dc", 2.7, 1.9],  // 0 утро
  ["#1b8cdc", "#74c8f3", "#e6f7fb", "#ffffff", "#ffffff", "#9fcbee", "#ffffff", 2.9, 2.0],  // 1 день
  ["#2f95d8", "#a7dcea", "#ffeab8", "#fff3cc", "#fffaf0", "#adc9e4", "#fff1d0", 2.8, 1.9],  // 2 после обеда
  ["#2b8fd6", "#8fcdec", "#ffe0a0", "#fff0b8", "#fff8e4", "#b9c0dc", "#ffe6b4", 2.8, 1.8],  // 3 золотой вечер
  ["#3a93dc", "#a3cdf0", "#ffd8bd", "#ffeccb", "#fff6ea", "#b7bbe2", "#ffe3c4", 2.7, 1.8],  // 4 закат
  ["#2a98e0", "#8ad3f5", "#fff0cc", "#fff8da", "#ffffff", "#a6cdee", "#fff1d6", 2.8, 1.9],  // 5 утро получки
].map((k) => k.map((v) => (typeof v === "string" ? new T.Color(v) : v)));
const now = SKY[0].map((v) => (v.isColor ? v.clone() : v));
function setTime(t) {
  const i = clamp(Math.floor(t), 0, SKY.length - 2), f = smooth(clamp(t - i));
  now.forEach((v, k) => { if (v.isColor) v.copy(SKY[i][k]).lerp(SKY[i + 1][k], f); else now[k] = lerp(SKY[i][k], SKY[i + 1][k], f); });
}

/* ---------- Облака ---------- */
const bytes = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0)).buffer;
export function cloudGeometry(part) {
  const g = new T.BufferGeometry(), q = new Uint16Array(bytes(part.p)), p = new Float32Array(q.length);
  for (let i = 0; i < q.length; i++) p[i] = part.lo[i % 3] + (q[i] / 65535) * part.size[i % 3];
  g.setAttribute("position", new T.BufferAttribute(p, 3)); g.setAttribute("normal", new T.BufferAttribute(new Int8Array(bytes(part.n)), 3, true));
  g.setAttribute("ao", new T.BufferAttribute(new Uint8Array(bytes(part.a)), 1, true)); g.setIndex(new T.BufferAttribute(new Uint16Array(bytes(part.i)), 1));
  return g;
}
export const cloudU = { light: { value: now[4] }, shade: { value: now[5] }, hor: { value: now[2] }, eye: { value: V() }, sun: { value: V(-0.45, 0.78, 0.44).normalize() }, box: { value: new T.Vector4(150, 170, 0, 62) } };
/* blob: мягкая тень того, кто сидит на облаке, в координатах самого облака */
export const cloudMaterial = (blob = new T.Vector4(0, 0, 0, 0), fogK = 1) => new T.ShaderMaterial({
  uniforms: { ...cloudU, blob: { value: blob }, fogK: { value: fogK } },
  vertexShader: `attribute float ao;uniform vec4 box;uniform vec3 eye;varying vec3 n,w,o;varying float a;
    void main(){a=ao;o=position;mat4 m=modelMatrix;
    #ifdef USE_INSTANCING
    mat4 k=instanceMatrix;vec2 c=eye.xz-box.zw;k[3].xz=c+mod(k[3].xz-c+box.xy*.5,box.xy)-box.xy*.5;m=m*k;
    #endif
    n=mat3(m)*normal;vec4 p=m*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
  fragmentShader: `uniform vec3 light,shade,hor,eye,sun;uniform vec4 blob;uniform float fogK;varying vec3 n,w,o;varying float a;
    void main(){vec3 N=normalize(n),E=normalize(eye-w);float d=length(eye-w);
    float l=dot(N,sun)*.5+.5;l=smoothstep(.22,1.,l)*mix(.25,1.,a);
    vec3 c=mix(shade,light,l);c=mix(c,shade*.93,smoothstep(.1,-.95,N.y)*.45);
    c=mix(c,light,pow(1.-max(dot(N,E),0.),3.)*.35);
    if(blob.z>0.){float s=length((o.xz-blob.xy)/blob.zw);c*=mix(vec3(1.),vec3(.52,.68,.76),(1.-smoothstep(.25,1.,s))*smoothstep(.2,.7,N.y)*.85);}
    c=mix(c,hor,smoothstep(26.,118.,d)*fogK);gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
    }`,
});

/* ---------- Золото ---------- */
let gold;
export function goldMaterial() {
  if (gold) return gold;
  gold = new T.MeshStandardMaterial({ color: "#ffc233", metalness: 0.62, roughness: 0.30, envMapIntensity: 2.2 });
  // Свет сверху вниз и косой блик, как на монете у самого Кубыша
  gold.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec2 vG;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvG=(modelMatrix*vec4(position,0.)).xy/length(modelMatrix[0].xyz);");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec2 vG;")
      .replace("#include <color_fragment>", "#include <color_fragment>\nfloat g=smoothstep(-1.05,1.05,vG.y-vG.x*.35);diffuseColor.rgb*=mix(vec3(.72,.60,.42),vec3(1.22,1.24,1.30),g);float b=vG.x+vG.y*.55;diffuseColor.rgb*=1.+.34*exp(-pow((b+.30)*4.2,2.))+.16*exp(-pow((b+.78)*9.,2.));");
  };
  return gold;
}
const G = {};
function letterK() {
  const s = new T.Shape();
  [[-0.30, -0.42], [-0.12, -0.42], [-0.12, -0.10], [-0.02, 0.0], [0.17, -0.42], [0.38, -0.42], [0.11, 0.12], [0.36, 0.42], [0.13, 0.42], [-0.12, 0.10], [-0.12, 0.42], [-0.30, 0.42]].forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
  const g = new T.ExtrudeGeometry(s, { depth: 0.045, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 2 });
  g.rotateX(-PI / 2); g.translate(0, 0.068, 0); return g;
}
export function coin(scale = 1, letter = true) {
  G.coin ||= new T.LatheGeometry([[0, 0.075], [0.72, 0.075], [0.75, 0.098], [0.95, 0.098], [1, 0.062], [1, -0.062], [0.95, -0.098], [0, -0.098]].reverse().map(([x, y]) => new T.Vector2(x, y)), 56);
  G.k ||= letterK();
  const o = new T.Group(), a = new T.Mesh(G.coin, goldMaterial()); a.castShadow = a.receiveShadow = true; o.add(a);
  if (letter) o.add(new T.Mesh(G.k, gold));
  o.scale.setScalar(scale); return o;
}

/* ---------- Предметы ---------- */
export function roundRect(w, h, r) {
  const s = new T.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
}
function face(w, h, r) {
  const g = new T.ShapeGeometry(roundRect(w, h, r), 20), p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  return g;
}
export function phone(tex, color = "#2f3a3c") {
  const w = 2.06, h = 4.38, o = new T.Group();
  const frame = new T.Mesh(new T.ExtrudeGeometry(roundRect(w + 0.10, h + 0.10, 0.36), { depth: 0.16, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 4, curveSegments: 20 }), new T.MeshStandardMaterial({ color, metalness: 0.6, roughness: 0.34 }));
  frame.position.z = -0.17; frame.castShadow = true; o.add(frame);
  const screen = new T.Mesh(face(w, h, 0.31), new T.MeshBasicMaterial({ map: tex, toneMapped: false, fog: false })); screen.position.z = 0.026; o.add(screen);
  return o;
}
function canvasTexture(w, h, draw) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const t = new T.CanvasTexture(c); t.anisotropy = 4; t.colorSpace = T.SRGBColorSpace; return t;
}
const numberTexture = (n) => canvasTexture(128, 128, (x) => { x.font = "600 72px Unbounded, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillStyle = "#6f4300"; x.fillText(n, 64, 70); });
function pillow() {
  const n = 26, p = [], ix = [], o = new T.Group();
  for (const s of [1, -1]) {
    const b = p.length / 3;
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) {
      const u = (i / n) * 2 - 1, v = (j / n) * 2 - 1, x = u * (1 - 0.09 * (1 - v * v) * abs(u)), y = v * (1 - 0.09 * (1 - u * u) * abs(v));
      const f = Math.pow(max(0, (1 - u ** 4) * (1 - v ** 4)), 0.42), dent = 0.16 * exp(-(u * u + v * v) * 26);
      p.push(x * 0.92, y * 0.70, s * (f * 0.50 - dent + 0.012 * sin(u * 9 + v * 7) * f));
    }
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const a = b + i * (n + 1) + j, q = [a, a + n + 1, a + 1, a + 1, a + n + 1, a + n + 2]; ix.push(...(s > 0 ? q : q.reverse())); }
  }
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals();
  const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: "#ff8d5c", roughness: 0.85 })); m.castShadow = m.receiveShadow = true; o.add(m);
  const knob = new T.Mesh(new T.SphereGeometry(0.075, 20, 12), new T.MeshStandardMaterial({ color: "#fff2d6", roughness: 0.7 })); knob.scale.z = 0.5; knob.position.z = 0.35; o.add(knob);
  return o;
}
function torii() {
  const o = new T.Group(), red = new T.MeshStandardMaterial({ color: "#e8402a", roughness: 0.55 }), dark = new T.MeshStandardMaterial({ color: "#2c3640", roughness: 0.6 }), snow = new T.MeshStandardMaterial({ color: "#ffffff", roughness: 0.9 }), rock = new T.MeshStandardMaterial({ color: "#5f8fc4", roughness: 0.95 });
  const add = (g, m, x, y, z, rz = 0) => { const k = new T.Mesh(g, m); k.position.set(x, y, z); k.rotation.z = rz; k.castShadow = k.receiveShadow = true; o.add(k); return k; };
  [1, -1].forEach((s) => { add(new T.CylinderGeometry(0.062, 0.078, 1.3, 20), red, s * 0.46, 0.65, 0, s * 0.05); add(new T.CylinderGeometry(0.095, 0.105, 0.14, 20), dark, s * 0.49, 0.07, 0); });
  add(new T.BoxGeometry(1.12, 0.10, 0.09), red, 0, 0.98, 0); add(new T.BoxGeometry(0.10, 0.18, 0.07), red, 0, 1.12, 0);
  const beam = (w, h, up, y, m, d) => { const s = new T.Shape(); s.moveTo(-w, up); s.quadraticCurveTo(0, -up * 0.55, w, up); s.lineTo(w + 0.03, up + h); s.quadraticCurveTo(0, h - up * 0.55, -w - 0.03, up + h); const g = new T.ExtrudeGeometry(s, { depth: d, bevelEnabled: false, curveSegments: 20 }); g.translate(0, 0, -d / 2); add(g, m, 0, y, 0); };
  beam(0.78, 0.10, 0.07, 1.22, red, 0.15); beam(0.86, 0.075, 0.085, 1.31, dark, 0.20);
  const fuji = (r0, r1, h, y, m) => { const g = new T.LatheGeometry(Array.from({ length: 9 }, (_, i) => { const t = i / 8; return new T.Vector2(lerp(r0, r1, Math.pow(t, 0.72)), t * h); }), 40); m.side = T.DoubleSide; add(g, m, 0.12, y, -0.75); };
  fuji(1.05, 0.40, 0.72, 0, rock); fuji(0.415, 0.15, 0.32, 0.70, snow); add(new T.CircleGeometry(0.15, 24).rotateX(-PI / 2), snow, 0.12, 1.02, -0.75);
  return o;
}
/* Кольцо замыкается, когда сумма накоплена */
function ring(R) {
  const o = new T.Group(), N = 120, arc = new T.CatmullRomCurve3(Array.from({ length: 73 }, (_, i) => V(sin((i / 72) * PI * 2) * R, cos((i / 72) * PI * 2) * R, 0)));
  const track = new T.Mesh(new T.TorusGeometry(R, 0.045, 12, 90), new T.MeshStandardMaterial({ color: "#ffffff", roughness: 0.7, transparent: true, opacity: 0.75 })); o.add(track);
  const g = new T.TubeGeometry(arc, N, 0.085, 14), m = new T.Mesh(g, goldMaterial()); m.castShadow = true; o.add(m);
  const cap = new T.SphereGeometry(0.085, 16, 12), a = new T.Mesh(cap, gold), b = new T.Mesh(cap, gold); a.position.y = R; o.add(a, b);
  o.fill = (k) => { const s = Math.round(k * N); g.setDrawRange(0, s * 14 * 6); const q = (s / N) * PI * 2; b.position.set(sin(q) * R, cos(q) * R, 0); };
  o.fill(0); return o;
}

/* Отражения для золота: маленькая студия, а не картинка из сети */
export function studio(renderer) {
  const s = new T.Scene(); s.background = new T.Color("#a9d4e6");
  const add = (c, x, y, z, w, h, k) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(k), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  add("#fff6dd", 0, 8, 3, 9, 4, 5); add("#ffd9a0", -8, 2, 2, 3, 9, 2.4); add("#ffffff", 8, 3, -2, 4, 8, 1.8); add("#e0a850", 0, -6, 0, 20, 20, 0.8); add("#fff0cc", -2.5, 3.2, 8, 9, 3.4, 2.6); add("#ffcf7a", 2, -1.6, 8, 12, 4, 1.1);
  const pm = new T.PMREMGenerator(renderer), t = pm.fromScene(s, 0.03).texture; pm.dispose(); return t;
}

/* ---------- Сцена ---------- */
export async function start(canvas, opts) {
  const renderer = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" });
  const small = opts.small, still = opts.still;
  let dpr = min(devicePixelRatio || 1, small ? 1.75 : 1.8);
  renderer.toneMapping = T.NeutralToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(30, 1, 0.1, 400), clouds = { ride: cloudGeometry(CLOUDS.ride), far1: cloudGeometry(CLOUDS.far1), far2: cloudGeometry(CLOUDS.far2) };
  scene.fog = new T.Fog("#fff", 30, 120); goldMaterial();

  const skyU = { c0: { value: now[0] }, c1: { value: now[1] }, c2: { value: now[2] }, cs: { value: now[3] }, cl: { value: now[4] } };
  const sky = new T.Mesh(new T.SphereGeometry(180, 48, 32), new T.ShaderMaterial({
    side: T.BackSide, depthWrite: false, uniforms: skyU,
    vertexShader: "varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader: `varying vec3 d;uniform vec3 c0,c1,c2,cs,cl;
      void main(){vec3 n=normalize(d);float h=n.y;
      vec3 c=mix(c2,mix(c2,vec3(1.),.62),smoothstep(0.,.075,h));c=mix(c,c1,smoothstep(.045,.20,h));c=mix(c,c0,smoothstep(.13,.42,h));
      float a=acos(clamp(dot(n,normalize(vec3(.16,.05,-1.))),-1.,1.));c=mix(c,mix(cs,vec3(1.),.35),.62*exp(-a*4.6));
      c=mix(c,cl,smoothstep(-.02,-.2,h)*.6);
      gl_FragColor=vec4(c,1.);
      #include <colorspace_fragment>
      }` }));
  sky.renderOrder = -10; scene.add(sky);

  const hemi = new T.HemisphereLight("#fff", "#cfe3ee", 1.8), key = new T.DirectionalLight("#fff", 2.6);
  key.castShadow = true; key.shadow.mapSize.setScalar(small ? 1024 : 2048); key.shadow.radius = 5; key.shadow.bias = -0.0006; key.shadow.normalBias = 0.03;
  Object.assign(key.shadow.camera, { left: -8, right: 8, top: 7, bottom: -6, near: 1, far: 34 });
  scene.add(hemi, key, key.target); scene.environment = studio(renderer); scene.environmentIntensity = 0.5;

  /* Море облаков внизу: сдвигается по кругу вместе с камерой */
  const o3 = new T.Object3D(), field = new T.Group(); scene.add(field);
  [["far1", small ? 46 : 74], ["far2", small ? 40 : 66]].forEach(([k, n]) => {
    const m = new T.InstancedMesh(clouds[k], cloudMaterial(), n); m.frustumCulled = false;
    for (let i = 0; i < n; i++) { const s = 3.2 + rnd() * 4.6; o3.position.set(rnd() * 150, -4.0 - s * 0.30 - rnd() * 1.4, rnd() * 170); o3.rotation.set(0, (rnd() - 0.5) * 1.6, 0); o3.scale.set(s, s * 0.62, s); o3.updateMatrix(); m.setMatrixAt(i, o3.matrix); }
    field.add(m);
  });
  const highM = cloudMaterial(undefined, 0.25), high = (small ? [] : [[13, 25, 3.0], [58, 17, 4.0]]).map(([x, y, s], i) => { const m = new T.Mesh(clouds[i % 2 ? "far1" : "far2"], highM); m.scale.set(s, s * 0.7, s); m.position.set(x, y, -82 - i * 5); m.userData.x = x; m.userData.y = y; scene.add(m); return m; });

  /* Дни: 15 монет с числами */
  const days = Array.from({ length: DAYS }, (_, k) => {
    const g = new T.Group(), c = coin(1, false), t = new T.Mesh(new T.PlaneGeometry(1.25, 1.25), new T.MeshBasicMaterial({ map: numberTexture(k + 1), transparent: true, depthWrite: false }));
    c.rotation.x = PI / 2; t.position.z = 0.09; g.add(c, t); path(k + 1, g.position); g.userData = { y: g.position.y + 0.42, s: 1, want: 1, gone: 0 }; scene.add(g); return g;
  });

  /* Облако-диван и Кубыш */
  const ride = new T.Group(), seat = new T.Mesh(clouds.ride, cloudMaterial(new T.Vector4(0.05, 0.12, 1.75, 0.62))); ride.add(seat); scene.add(ride);
  const TL = new T.TextureLoader(), tex = async (n) => { const t = await TL.loadAsync(`/assets/home/img/${n}.webp`); t.colorSpace = T.SRGBColorSpace; t.anisotropy = min(8, renderer.capabilities.getMaxAnisotropy()); return t; };
  const HEIGHT = { lean: 2.3, toss: 2.15, medal: 2.45, coins34: 2.85, bite: 2.35 }, poses = {}, tint = new T.Color();
  /* Картинка с объемом: сетка выгнута по силуэту, поэтому при повороте предмет не выглядит плоским */
  const relief = async (name, h) => {
    const t = await tex("k-" + name), d = POSES[name], w = h / d.ratio, g = new T.PlaneGeometry(w, h, d.w, d.h), z = new Uint8Array(bytes(d.z)), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, (z[i] / 255) * h * 0.24);
    g.translate(0, h / 2 - 0.05, 0);
    const m = new T.Mesh(g, new T.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.03, toneMapped: false, fog: false })); m.renderOrder = 4; renderer.initTexture(t);
    return { m, w, h, open: t };
  };
  const loadPose = async (name) => { const p = await relief(name, HEIGHT[name]); p.m.visible = false; mascot.add(p.m); poses[name] = p; };
  const mascot = new T.Group(); mascot.position.set(0, 0.03, 0.05); ride.add(mascot);
  const K = { pose: "", next: "", t: 1, sq: 0, sv: 0, joy: 0, blink: 0, at: 2.4 };
  const toss = coin(0.34); ride.add(toss); toss.visible = false;
  function mascotTick(dt) {
    if (K.t >= 1 && S.pose && S.pose !== K.pose && poses[S.pose]) { K.next = S.pose; K.t = K.pose && !still ? 0 : 0.5; }
    if (K.t < 1) {
      const was = K.t; K.t = min(1, K.t + dt / 0.6);
      if (K.pose !== K.next && (K.t >= 0.5 || !K.pose || still)) { if (poses[K.pose]) poses[K.pose].m.visible = false; K.pose = K.next; poses[K.pose].m.visible = true; const w = poses[K.pose].w; seat.material.uniforms.blob.value.set(0.05, 0.12, w * 0.56, 0.62); }
      if (still) K.t = 1; if (was < 1 && K.t >= 1) K.sv = -2.6;
    }
    K.sv += (-K.sq * 150 - K.sv * 12) * dt; K.sq += K.sv * dt;
    if (K.joy > 0) { K.joy = max(0, K.joy - dt * 1.9); if (!K.joy) K.sv = -3; }
    const j = 1 - K.joy, hop = K.joy ? 4 * j * (1 - j) * 0.9 : 0, turn = K.t < 0.5 ? K.t * PI : (K.t - 1) * PI;
    mascot.position.y = 0.03 + hop + (K.t < 1 ? sin(K.t * PI) * 0.75 : 0);
    mascot.rotation.set(pointer.sy * 0.05, turn + pointer.sx * 0.20 + view.yaw, (still ? 0 : sin(clock * 0.8) * 0.010));
    const q = K.sq + (still ? 0 : sin(clock * 1.9) * 0.008); mascot.scale.set(1 - q * 0.55, 1 + q, 1 - q * 0.55);
    const P = poses[K.pose]; if (!P) return;
    if (K.pose === "lean" && P.shut) { if (clock > K.at) { K.blink = 0.15; K.at = clock + 2.6 + Math.random() * 3; } K.blink -= dt; const t = K.blink > 0 ? P.shut : P.open; if (P.m.material.map !== t) P.m.material.map = t; }
    P.m.material.color.copy(tint.set("#ffffff")).lerp(now[6], 0.35);
    toss.visible = K.pose === "toss" && K.t > 0.6; if (toss.visible) { const p = still ? 0.42 : (clock * 0.62) % 1; toss.position.set(-P.w * 0.395, P.h * 0.80 + 4 * p * (1 - p) * 0.95, 0.30); toss.rotation.set(PI / 2 + p * PI * 4 + 0.35, 0, 0.25); }
  }

  /* Получка на три части: высота стопки это сумма, одна монета 3 000 ₽ */
  const split = [[7, 2.55, -0.5], [9, 4.3, -1.5], [4, 6.05, -0.5]].map(([n, dx, z], k) => {
    if (small) { dx = -1.55 + k * 1.75; z = -2.6 + (k === 1 ? -0.5 : 0); }
    const g = new T.Group(), m = new T.Mesh(clouds.far1, cloudMaterial(new T.Vector4(0, 0, 1.0, 0.75))); m.scale.set(0.72, 0.5, 0.8); m.position.y = -0.42; g.add(m); g.position.copy(path(1)).add(V(dx, 0, z)); g.userData = { y: g.position.y + (small ? 2.0 : 0.15), up: 0 };
    const cs = Array.from({ length: n }, (_, i) => { const c = coin(0.6, i === n - 1); c.position.set((rnd() - 0.5) * 0.07, 14, (rnd() - 0.5) * 0.07); c.rotation.y = rnd() * 0.6 - 0.3; c.rotation.x = 0; g.add(c); return { o: c, y: 0.03 + i * 0.122, cur: 14, v: 0, at: 0 }; });
    scene.add(g); return { g, cs, n };
  });

  /* Телефоны с настоящими экранами поднимаются из облаков рядом с Кубышем */
  const phones = {};
  const addPhone = (n) => tex(n).then((t) => { const p = phone(t); p.visible = false; scene.add(p); renderer.initTexture(t); phones[n] = { o: p, up: 0 }; });

  /* Покупка: коробка с кроссовками падает на облако */
  const box = new T.Group();
  {
    const card = new T.MeshStandardMaterial({ color: "#e8562a", roughness: 0.7 }), lid = new T.MeshStandardMaterial({ color: "#fff7e2", roughness: 0.7 });
    const b = new T.Mesh(new T.BoxGeometry(1.25, 0.46, 0.78), card), l = new T.Mesh(new T.BoxGeometry(1.31, 0.16, 0.84), lid), st = new T.Mesh(new T.BoxGeometry(0.2, 0.165, 0.845), card);
    b.position.y = 0.23; l.position.y = 0.50; st.position.set(0.25, 0.501, 0); [b, l, st].forEach((m) => { m.castShadow = m.receiveShadow = true; box.add(m); });
    box.position.set(small ? -1.2 : -1.55, 9, small ? 0.95 : 0.6); box.rotation.y = 0.62; box.scale.setScalar(small ? 0.72 : 0.84); box.userData = { y: 9, v: 0, on: false }; ride.add(box);
  }

  /* Цели: видны впереди с самого начала, кольцо показывает долю накопленного */
  const wall = canvasTexture(256, 544, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, "#1c5fd0"); g.addColorStop(0.55, "#53b7f0"); g.addColorStop(1, "#ffd27a"); x.fillStyle = g; x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; x.textAlign = "center"; x.font = "600 62px Unbounded"; x.fillText("9:41", w / 2, 130); });
  const goals = [[0.62, 0.75, 0.25, -2.2], [0.64, 3.45, 0.95, -3.6], [0.41, 6.15, 0.25, -2.2]].map(([share, dx, y, z], n) => {
    if (small) { dx = [-1.7, 0.35, 2.2][n]; y = [1.6, 3.9, 1.9][n]; z = [-3.6, -4.6, -3.2][n]; }
    const g = new T.Group(), c = new T.Mesh(clouds[n === 1 ? "far1" : "far2"], cloudMaterial(new T.Vector4(n === 1 ? 0 : 0.45, 0, 1.2, 0.8))); c.scale.set(0.86, 0.6, 0.9); c.position.set(n === 1 ? 0 : -0.45, -0.52, 0); g.add(c);
    const item = [pillow, () => { const p = phone(wall, "#f08a3c"); p.scale.setScalar(0.36); p.position.y = 0.05; const w = new T.Group(); w.add(p); return w; }, torii][n](), hold = new T.Group(); hold.add(item); hold.position.y = [0.72, 0.86, 0.02][n]; hold.rotation.y = [-0.55, -0.35, -0.22][n]; if (n === 0) { hold.rotation.z = 0.12; hold.rotation.x = -0.18; } g.add(hold);
    const r = ring(1.22); r.position.set(0, 0.98, n === 2 ? -1.75 : -0.55); if (n === 2) r.scale.setScalar(1.16); g.add(r);
    g.position.copy(path(9)).add(V(dx, y, z)); g.userData = { y: g.position.y, top: n === 2 ? 2.42 : 2.28 }; scene.add(g); return { g, r, share, k: 0 };
  });

  /* Траты: карточки операций сами летят в телефон */
  const spends = [["Альфа-Банк", "Кофейня", "320 ₽", "#e23b2e"], ["Озон Банк", "Такси", "386 ₽", "#2f62e0"], ["СМС от банка", "Аптека", "540 ₽", "#3f9a2c"], ["Т-Банк", "Продукты", "1 480 ₽", "#e0a400"], ["Сбер", "Обед", "490 ₽", "#1f9a5a"], ["Яндекс Банк", "Кино", "700 ₽", "#d9486e"]].map(([from, a, b, color], i) => {
    const t = canvasTexture(640, 200, (x, w, h) => {
      x.fillStyle = "#fffdf4"; x.fillRect(0, 0, w, h); x.fillStyle = color; x.beginPath(); x.roundRect(34, 46, 108, 108, 30); x.fill(); x.textBaseline = "middle";
      // колокольчик у пушей, облачко у СМС: рисуем сами, логотипы банков не берем
      x.fillStyle = x.strokeStyle = "#fff"; if (from.startsWith("СМС")) { x.beginPath(); x.roundRect(62, 74, 52, 40, 15); x.fill(); x.beginPath(); x.moveTo(70, 108); x.lineTo(70, 126); x.lineTo(88, 112); x.fill(); } else { x.beginPath(); x.moveTo(62, 114); x.quadraticCurveTo(70, 106, 70, 92); x.arc(88, 92, 18, Math.PI, 0); x.quadraticCurveTo(106, 106, 114, 114); x.fill(); x.beginPath(); x.arc(88, 119, 8, 0, Math.PI); x.fill(); }
      x.fillStyle = "#56707c"; x.font = "500 30px Onest"; x.fillText(from, 174, 66); x.fillStyle = "#0c2b3a"; x.font = "600 40px Onest"; x.fillText(a, 174, 128); x.font = "600 36px Unbounded"; x.textAlign = "right"; x.fillText(b, w - 34, 128); x.textAlign = "left"; });
    const m = new T.Mesh(G.card ||= face(2.08, 0.65, 0.17), new T.MeshBasicMaterial({ map: t, toneMapped: false, fog: false, transparent: true, side: T.DoubleSide })); m.visible = false; scene.add(m);
    return { m, a: rnd() * PI * 2, h: [0.62, 0.2, 0.9, 0.4, 0.75, 0.05][i], at: i / 6 };
  });

  /* Следующая получка: сундук из приложения на своем облаке */
  const isle = new T.Group(), chest = { open: 0, sq: 0, v: 0 }; isle.position.copy(path(DAYS)).add(small ? V(1.15, 2.2, -4.4) : V(3.6, 0.15, -1.5)); scene.add(isle);
  { const base = new T.Mesh(clouds.ride, cloudMaterial(new T.Vector4(-0.05, 0.1, 1.35, 0.6))); base.scale.set(0.86, 0.85, 1); isle.add(base); }
  const loadChest = async (n) => { const c = await relief("chest-" + n, n === "open" ? 2.5 : 1.98); c.m.visible = false; c.m.position.set(n === "open" ? 0 : 0.06, 0.02, 0.05); isle.add(c.m); chest[n + "M"] = c.m; };

  /* ---------- Камера ---------- */
  const S = { split: false, phone: "", goals: false, chest: false, pose: "lean" };
  const view = { time: 0, frame: 1, h: 1.9, look: 1.2, yaw: 0, dx: 0, shiftX: 0, shiftY: 0, ride: 1, px: 0, py: 0 }, want = { ...view };
  const pointer = { x: 0, y: 0, sx: 0, sy: 0 }, tmp = V(), proj = V(), here = V();
  let size = { w: 1, h: 1 }, clock = 0, target = 0, day = 0, shown = -1, onDay = opts.onDay || (() => {});
  function resize() { size = { w: canvas.clientWidth || innerWidth, h: canvas.clientHeight || innerHeight }; renderer.setPixelRatio(dpr); renderer.setSize(size.w, size.h, false); cam.aspect = size.w / size.h; }
  function move(dt, snap) {
    const e = snap ? 1 : 1 - exp(-dt * 3.4), was = day; day += (target - day) * (snap ? 1 : 1 - exp(-dt * 2.6)); if (abs(target - day) < 0.002) day = target;
    const speed = snap ? 0 : (day - was) / max(dt, 0.001);
    for (const k in view) view[k] += (want[k] - view[k]) * e;
    pointer.sx += (pointer.x - pointer.sx) * min(1, dt * 4); pointer.sy += (pointer.y - pointer.sy) * min(1, dt * 4);
    path(day, here); ride.position.copy(here); ride.position.y += still ? 0 : sin(clock * 0.9) * 0.06; ride.scale.setScalar(view.ride); ride.rotation.z = clamp(-speed * 0.02, -0.08, 0.08); ride.rotation.x = clamp(-speed * 0.03, -0.1, 0.1);
    ride.position.x += view.px; ride.position.y += view.py;
    // frame: сколько единиц мира видно по высоте у Кубыша; на телефоне кадр считается от ширины
    // low: на коротких телефонах сцена отъезжает и опускается; squat: в почти квадратном окне отъезжает и уходит вправо, чтобы не спорить с текстом
    const low = small && size.w < 500 ? max(0, 780 / size.h - 1) : 0, squat = cam.aspect > 1 ? max(1, 1.62 / cam.aspect) - 1 : 0, tall = max(view.frame, view.frame * 0.60 / cam.aspect) * (1 + low * 1.5) * (1 + squat), dist = tall / (2 * Math.tan((cam.fov * PI) / 360));
    cam.position.set(here.x + view.dx + pointer.sx * 0.5, here.y + view.h + pointer.sy * -0.25, here.z + dist);
    cam.lookAt(tmp.set(here.x + view.dx + pointer.sx * 0.12, here.y + view.look, here.z));
    cam.setViewOffset(size.w, size.h, -(view.shiftX + min(squat * 0.13, 0.03)) * size.w, -(view.shiftY + low * 0.22) * size.h, size.w, size.h);
    const n = Math.round(day); if (n !== shown) { shown = n; onDay(n); }
  }
  const project = (v) => { proj.copy(v).project(cam); return { x: (proj.x * 0.5 + 0.5) * size.w, y: (-proj.y * 0.5 + 0.5) * size.h }; };

  function world(dt) {
    setTime(view.time); scene.fog.color.copy(now[2]); hemi.color.copy(now[4]); hemi.groundColor.copy(now[5]); hemi.intensity = now[8] * 0.72; key.color.copy(now[6]); key.intensity = now[7]; cloudU.eye.value.copy(cam.position);
    key.target.position.set(here.x + view.dx, here.y, here.z - 0.8); key.position.copy(key.target.position).add(V(-5.5, 9.5, 8.5));
    sky.position.copy(cam.position); field.position.y = here.y * 0.9;
    high.forEach((m, i) => { m.position.set(cam.position.x * 0.98 + m.userData.x + sin(clock * 0.03 + i * 1.9) * 4, here.y + m.userData.y, cam.position.z - 96 - i * 5); });
    days.forEach((g, k) => {
      const u = g.userData, past = day > k + 0.86; u.s += (S.split || (S.goals && k > 8) ? -u.s : u.want - u.s) * (still ? 1 : min(1, dt * 4)); u.gone = clamp(u.gone + (past ? dt : -dt) * (still ? 99 : 1.7));
      const j = u.gone; g.visible = j < 1 && u.s > 0.02 && k + 1 - day < 13; g.position.y = u.y + (still ? 0 : sin(clock * 1.2 + k * 0.9) * 0.05) + sin(min(1, j * 1.15) * PI * 0.5) * 2.1; g.rotation.y = 0.28 * sin(clock * 0.7 + k * 0.8) + j * PI * 3; g.scale.setScalar(0.43 * u.s * (1 - smooth(clamp((j - 0.55) / 0.45))));
    });
    split.forEach((s, k) => {
      const u = s.g.userData; u.up += ((S.split ? 1 : 0) - u.up) * (still ? 1 : 1 - exp(-dt * (4 - k * 0.7))); s.g.visible = u.up > 0.01; s.g.position.y = lerp(u.y - 6, u.y, u.up);
      s.cs.forEach((c, i) => { if (S.split && u.up > 0.7) { c.at += dt; if (still) c.cur = c.y; else if (c.at > i * 0.09) { c.v -= 34 * dt; c.cur += c.v * dt; if (c.cur < c.y) { c.cur = c.y; c.v = -c.v * 0.22; } } } else if (!S.split) { c.cur = min(14, c.cur + dt * 26); c.v = c.at = 0; } c.o.position.y = c.cur; c.o.visible = c.cur < 9; });
    });
    for (const n in phones) {
      const p = phones[n]; p.up += ((S.phone === n ? 1 : 0) - p.up) * (still ? 1 : 1 - exp(-dt * 3)); p.o.visible = p.up > 0.004; const k = smooth(p.up);
      p.o.position.set(here.x + (small ? 1.05 : 2.05), here.y + lerp(-5.2, small ? 1.55 : 1.45, k) + (still ? 0 : sin(clock * 0.9 + 1) * 0.05), here.z - 0.95); p.o.rotation.set(-0.04, (small ? -0.14 : -0.24) + pointer.sx * 0.10 + (1 - p.up) * 0.9, 0.03);
    }
    { const u = box.userData; if (u.on) { u.v -= 34 * dt; u.y += u.v * dt; if (u.y < 0.02) { if (u.v < -3) K.sv = -2.2; u.y = 0.02; u.v = u.v < -4 ? -u.v * 0.22 : 0; } } else { u.y = min(9, u.y + dt * 20); u.v = 0; } if (still) u.y = u.on ? 0.02 : 9; box.position.y = u.y; box.visible = u.y < 8; }
    goals.forEach((g, i) => { const k = S.goals ? g.share : 0, n = still ? k : g.k + (k - g.k) * min(1, dt * (2.2 - i * 0.35)); if (abs(n - g.k) > 0.0005) g.r.fill((g.k = n)); const u = g.g.userData, on = S.goals || (day < 0.6 && !S.split) ? 1 : 0; u.s = still ? on : (u.s ?? 1) + (on - (u.s ?? 1)) * min(1, dt * 5); g.g.scale.setScalar(max(0.001, u.s)); g.g.position.y = u.y - (small && !S.goals ? [2.5, 3.4, 2.5][i] : 0) + (still ? 0 : sin(clock * 0.8 + i * 2) * 0.05); g.g.visible = u.s > 0.02; });
    { const p = phones.bank, up = p ? p.up : 0; spends.forEach((s, i) => { s.m.visible = up > 0.25; if (!s.m.visible) return; const f = still ? 0.12 + s.at * 0.5 : (clock * 0.13 + s.at) % 1, k = smooth(clamp((f - 0.25) / 0.62)), side = i % 2 ? 1 : -1;
      const x0 = p.o.position.x + (small ? (side > 0 ? -1.35 : -1.75) : (side > 0 ? -1.75 : -2.75)) + sin(clock * 0.7 + i) * 0.10, y0 = here.y + (small ? 1.75 : 0.6) + s.h * (small ? 0.8 : 3.0) + (1 - f) * (small ? 0.3 : 0.9), z0 = here.z - 0.1 + (i % 3) * 0.25;
      s.m.position.set(lerp(x0, p.o.position.x, k), lerp(y0, p.o.position.y + 0.3, k), lerp(z0, p.o.position.z + 0.12, k)); s.m.scale.setScalar(min(smooth(clamp(f / 0.12)), 1 - 0.6 * k) * (small ? 0.62 : 0.84)); s.m.material.opacity = 1 - smooth(clamp((k - 0.5) / 0.35)); s.m.rotation.set(0, -side * 0.3 * (1 - k), side * 0.10 * sin(clock + i)); }); }
    { const u = isle.userData, on = S.chest ? 1 : 0; u.s = still ? on : (u.s ?? 0) + (on - (u.s ?? 0)) * min(1, dt * 4); isle.scale.setScalar(max(0.001, u.s)); isle.visible = u.s > 0.02;
      if (chest.openM && chest.closedM) { const was = chest.open; chest.open = clamp(chest.open + (S.chest ? dt : -9 * dt)); const o = still ? S.chest : chest.open > 0.9; if (o && was <= 0.9) chest.v = 3.4; chest.v += (-chest.sq * 150 - chest.v * 10) * dt; chest.sq += chest.v * dt; chest.openM.visible = o; chest.closedM.visible = !o; const q = still ? 0 : chest.sq - (o ? 0 : 0.10 * smooth(clamp((chest.open - 0.55) / 0.35))); [chest.openM, chest.closedM].forEach((m) => { m.scale.set(1 - q * 0.5, 1 + q, 1); m.rotation.y = pointer.sx * 0.16; m.material.color.copy(tint.set("#ffffff")).lerp(now[6], 0.35); }); } }
  }

  /* ---------- Цикл ---------- */
  let last = 0, running = false, raf = 0, slow = 0, frames = 0;
  function frame(ms) {
    raf = running ? requestAnimationFrame(frame) : 0;
    const gap = ms - last; last = ms; step(min(0.05, gap / 1000 || 0.016));
    if (frames++ > 30 && frames <= 120) { slow += gap > 24 ? 1 : 0; if (frames === 120 && slow > 45 && dpr > 1) { dpr = max(1, dpr * 0.72); resize(); } }
  }
  function step(dt, snap) { clock += dt; move(dt, snap || still); mascotTick(dt); world(dt); renderer.render(scene, cam); opts.onFrame && opts.onFrame(api); }
  const headAt = (k) => tmp.copy(ride.position).setY(ride.position.y + (poses[K.pose]?.h || 2.2) * k * view.ride);
  const api = {
    set: (o) => Object.assign(want, o), state: (o) => Object.assign(S, o), goto: (d) => { target = clamp(d, 0, DAYS); },
    play() { if (!running) { running = true; last = performance.now(); raf = requestAnimationFrame(frame); } }, pause() { running = false; cancelAnimationFrame(raf); },
    snap() { clock += 0.02; move(0.02, true); for (let i = 0; i < 60; i++) { clock += 0.02; move(0.02, true); mascotTick(0.02); world(0.02); } step(0.016, true); },
    resize, pointer, small,
    cheer() { if (K.t >= 1 && !K.joy) K.joy = 1; }, hit(x, y) { const p = project(headAt(0.5)), r = size.h * 0.17 * view.ride; return abs(p.x - x) < r * 1.2 && abs(p.y - y) < r; },
    mascotTop: () => project(headAt(1.0)), splitTop: (k) => { const s = split[k]; return project(tmp.copy(s.g.position).setY(s.g.position.y + 0.25 + s.n * 0.122)); },
    goalTop: (k) => { const g = goals[k].g; return project(tmp.copy(g.position).setY(g.position.y + g.userData.top)); },
    buy(on) { box.userData.on = on; }, daysFrom(i, s) { days.forEach((g, k) => (g.userData.want = k + 1 >= i ? s : 1)); },
  };
  resize();
  await Promise.all([loadPose("lean"), tex("k-lean-blink").then((t) => { poses.shut = t; renderer.initTexture(t); })]); poses.lean.shut = poses.shut; delete poses.shut;
  // Остальное догружается, пока человек читает первый экран
  api.rest = Promise.all([...["toss", "medal", "coins34", "bite"].map(loadPose), ...["home", "pace-fast", "pace-calm", "afford", "future", "bank"].map(addPhone), loadChest("open"), loadChest("closed")]);
  if (opts.waitAll || still) await api.rest;
  return api;
}
