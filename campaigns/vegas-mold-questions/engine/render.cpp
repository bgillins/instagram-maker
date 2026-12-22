// build: g++ -O3 -march=native -ffast-math -mrecip=none -fno-finite-math-only -std=c++17 -w -o render engine/render.cpp -lpthread
// (-mrecip=none matters: without it fast-math square roots return NaN near zero, seen as a flashing cyan square)
// Photo-plate animation engine. Pure C++17, CPU only, multithreaded.
// Each shot re-projects high-resolution photo plates through a depth map (real parallax), then adds
// physically placed water, growth, rain, dust and light in linear colour. Frames go to stdout as RGB24.
//   render <root> <video#> [firstFrame lastFrame [step]]  > frames.rgb
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <map>
#include <sstream>
#include <string>
#include <thread>
#include <vector>
using std::vector; using std::string;
typedef float F;
static const int W = 1080, H = 1920; static const F PI = 3.14159265f;
struct V { F r, g, b; };
static inline V operator+(V a, V b) { return {a.r + b.r, a.g + b.g, a.b + b.b}; }
static inline V operator-(V a, V b) { return {a.r - b.r, a.g - b.g, a.b - b.b}; }
static inline V operator*(V a, V b) { return {a.r * b.r, a.g * b.g, a.b * b.b}; }
static inline V operator*(V a, F s) { return {a.r * s, a.g * s, a.b * s}; }
static inline F lum(V a) { return .2126f * a.r + .7152f * a.g + .0722f * a.b; }
static inline F cl(F x, F a = 0, F b = 1) { return x < a ? a : x > b ? b : x; }
static inline F ss(F a, F b, F x) { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); }
static inline F mix(F a, F b, F t) { return a + (b - a) * t; }
static inline V mix(V a, V b, F t) { return a + (b - a) * t; }
static inline V sat(V c, F s) { F l = lum(c); return V{l, l, l} + (c - V{l, l, l}) * s; }
static F LIN[256]; static uint8_t ENC[4097];
static F enc1(F x) { x = cl(x); return x <= .0031308f ? x * 12.92f : 1.055f * powf(x, 1 / 2.4f) - .055f; }

// ---------- images
struct Img { int w = 0, h = 0, c = 0; vector<vector<uint8_t>> m; vector<int> mw, mh; };
static string ROOT;
static Img* load(const string& n) {
    static std::map<string, Img*> C; auto it = C.find(n); if (it != C.end()) return it->second;
    FILE* f = fopen((ROOT + "/build/raw/" + n + ".raw").c_str(), "rb"); if (!f) { fprintf(stderr, "missing plate %s\n", n.c_str()); exit(1); }
    Img* I = new Img; int hd[3]; if (fread(hd, 4, 3, f) != 3) exit(1); I->w = hd[0]; I->h = hd[1]; I->c = hd[2]; vector<uint8_t> d((size_t)I->w * I->h * I->c); if (fread(d.data(), 1, d.size(), f) != d.size()) exit(1); fclose(f);
    I->m.push_back(std::move(d)); I->mw.push_back(I->w); I->mh.push_back(I->h);
    while (I->mw.back() > 8 && I->mh.back() > 8) {
        int w = I->mw.back(), h = I->mh.back(), a = w / 2, b = h / 2, c = I->c; vector<uint8_t> o((size_t)a * b * c); const vector<uint8_t>& s = I->m.back();
        for (int y = 0; y < b; y++) for (int x = 0; x < a; x++) for (int k = 0; k < c; k++) {
            uint8_t q[4] = {s[((size_t)2 * y * w + 2 * x) * c + k], s[((size_t)2 * y * w + 2 * x + 1) * c + k], s[((size_t)(2 * y + 1) * w + 2 * x) * c + k], s[((size_t)(2 * y + 1) * w + 2 * x + 1) * c + k]};
            o[((size_t)y * a + x) * c + k] = c == 3 ? (uint8_t)(enc1((LIN[q[0]] + LIN[q[1]] + LIN[q[2]] + LIN[q[3]]) * .25f) * 255 + .5f) : (uint8_t)((q[0] + q[1] + q[2] + q[3] + 2) / 4); }
        I->m.push_back(std::move(o)); I->mw.push_back(a); I->mh.push_back(b);
    }
    C[n] = I; return I;
}
static inline V tap(const Img* I, int l, F u, F v) {
    int w = I->mw[l], h = I->mh[l]; F x = cl(u) * w - .5f, y = cl(v) * h - .5f; int x0 = (int)floorf(x), y0 = (int)floorf(y); F fx = x - x0, fy = y - y0;
    int xa = std::max(0, x0), xb = std::min(w - 1, x0 + 1), ya = std::max(0, y0), yb = std::min(h - 1, y0 + 1); const uint8_t* d = I->m[l].data(); V o; F* p = &o.r;
    const uint8_t *A = d + ((size_t)ya * w + xa) * 3, *B = d + ((size_t)ya * w + xb) * 3, *C = d + ((size_t)yb * w + xa) * 3, *D = d + ((size_t)yb * w + xb) * 3; F a = (1 - fx) * (1 - fy), b = fx * (1 - fy), c = (1 - fx) * fy, e = fx * fy;
    for (int k = 0; k < 3; k++) p[k] = LIN[A[k]] * a + LIN[B[k]] * b + LIN[C[k]] * c + LIN[D[k]] * e; return o;
}
static inline V tex(const Img* I, F u, F v, F lod) { lod = cl(lod, 0, (F)I->m.size() - 1.001f); int l = (int)lod; F f = lod - l; V a = tap(I, l, u, v); return f < .04f ? a : mix(a, tap(I, l + 1, u, v), f); }
static inline V tile(const Img* I, F u, F v, F lod) { return tex(I, u - floorf(u), v - floorf(v), lod); }
static inline F mono(const Img* I, F u, F v) {
    int w = I->w, h = I->h; F x = cl(u) * w - .5f, y = cl(v) * h - .5f; int x0 = (int)floorf(x), y0 = (int)floorf(y); F fx = x - x0, fy = y - y0; int xa = std::max(0, x0), xb = std::min(w - 1, x0 + 1), ya = std::max(0, y0), yb = std::min(h - 1, y0 + 1); const uint8_t* d = I->m[0].data();
    return ((d[(size_t)ya * w + xa] * (1 - fx) + d[(size_t)ya * w + xb] * fx) * (1 - fy) + (d[(size_t)yb * w + xa] * (1 - fx) + d[(size_t)yb * w + xb] * fx) * fy) / 255;
}
// ---------- noise (tileable fbm, 1024^2) and hashes
static uint32_t hs(uint32_t x) { x ^= x >> 16; x *= 0x7feb352du; x ^= x >> 15; x *= 0x846ca68bu; x ^= x >> 16; return x; }
static F rnd(int a, int b = 0, int c = 0) { return (hs(a * 73856093u ^ hs(b * 19349663u ^ hs(c * 83492791u + 11u))) & 0xffffff) / 16777216.f; }
static const int NS = 1024; static vector<F> NT(NS* NS), NP(NS* NS);
static void initNoise() {
    auto gen = [](vector<F>& T, int seed, int oct, int base) { std::fill(T.begin(), T.end(), 0.f); F amp = 1; for (int o = 0; o < oct; o++, amp *= .5f) { int n = base << o; for (int y = 0; y < NS; y++) for (int x = 0; x < NS; x++) { F fx = x * (F)n / NS, fy = y * (F)n / NS; int ix = (int)fx, iy = (int)fy; fx -= ix; fy -= iy; F u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy); auto g = [&](int a, int b) { return rnd((a + n) % n, (b + n) % n, seed + o * 17); }; T[y * NS + x] += amp * (mix(mix(g(ix, iy), g(ix + 1, iy), u), mix(g(ix, iy + 1), g(ix + 1, iy + 1), u), v) - .5f); } } F s = 0; for (F q : T) s += q * q; s = sqrtf(s / T.size()); for (F& q : T) q = cl(.5f + q / s * .22f); };
    gen(NT, 5, 6, 8); gen(NP, 91, 2, 16);
}
static inline F smp(const vector<F>& T, F x, F y) { x = (x - floorf(x)) * NS; y = (y - floorf(y)) * NS; int a = (int)x & 1023, b = (int)y & 1023; F fx = x - (int)x, fy = y - (int)y; int c = (a + 1) & 1023, d = (b + 1) & 1023; return mix(mix(T[b * NS + a], T[b * NS + c], fx), mix(T[d * NS + a], T[d * NS + c], fx), fy); }
static inline F N(F x, F y) { return smp(NT, x, y); }   // rough fbm, period 1 (8 cells)
static inline F S(F x, F y) { return smp(NP, x, y); }   // smooth, period 1 (16 cells)

// ---------- camera over a plate. (cx,cy) looks at the centre; k = dolly parallax, (sx,sy) = sideways parallax
struct Cam {
    F cx = .5f, cy = .5f, z = 1.1f, k = 0, sx = 0, sy = 0, ax = 1; const Img* D = nullptr;
    inline F dep(F u, F v) const { return D ? mono(D, u, v) : .5f; }
    inline void inv(F X, F Y, F& u, F& v) const { F d = .5f; u = v = 0; int n = D ? 5 : 1; for (int i = 0; i < n; i++) { F q = z * (1 + k * (d - .5f)); u = cx + (X - .5f - sx * (d - .5f)) * ax / q; v = cy + (Y - .5f - sy * (d - .5f)) / q; if (D) d = mix(d, dep(u, v), i ? .8f : 1.f); } }
    inline void fwd(F u, F v, F& X, F& Y) const { F d = dep(u, v), q = z * (1 + k * (d - .5f)); X = .5f + (u - cx) * q / ax + sx * (d - .5f); Y = .5f + (v - cy) * q + sy * (d - .5f); }
    inline F lod(const Img* I) const { return log2f(I->w * ax / (W * z)) - .55f; }
};
static Cam hand(Cam c, F t, F a = 1) { c.cx += a * .0022f * (sinf(t * 1.1f) + .5f * sinf(t * 2.3f + 1)) / c.z; c.cy += a * .0016f * (sinf(t * 1.37f + 2) + .5f * sinf(t * 2.9f)) / c.z; // keep the frame inside the photo
    F q = c.z * (1 - .5f * fabsf(c.k)), hx = (.5f + .5f * fabsf(c.sx)) * c.ax / q, hy = (.5f + .5f * fabsf(c.sy)) / q; c.cx = hx < .5f ? cl(c.cx, hx, 1 - hx) : .5f; c.cy = hy < .5f ? cl(c.cy, hy, 1 - hy) : .5f; return c; }

// ---------- frame buffer and threading
static vector<V> FB(W* H), TMP(W* H); static int NT_ = 4;
static void par(int n, const std::function<void(int)>& f) { std::atomic<int> i{0}; vector<std::thread> T; for (int k = 0; k < NT_; k++) T.emplace_back([&] { for (int j; (j = i++) < n;) f(j); }); for (auto& t : T) t.join(); }
typedef std::function<V(F, F, F)> Shade;     // (X, Y in 0..1 screen, sub-frame time offset 0..1)
static void shadeAll(const Shade& f, int ns = 4, F y0 = 0, F y1 = 1) {
    static const F J[8][2] = {{.125f, .375f}, {.625f, .125f}, {.375f, .875f}, {.875f, .625f}, {.25f, .06f}, {.75f, .94f}, {.06f, .69f}, {.94f, .31f}};
    par(H, [&](int y) { if ((y + .5f) / H < y0 || (y + .5f) / H >= y1) return; for (int x = 0; x < W; x++) { V a{0, 0, 0}; int rot = (int)(rnd(x, y, 7) * ns); for (int s = 0; s < ns; s++) a = a + f((x + J[s][0]) / W, (y + J[s][1]) / H, (((s + rot) % ns) + .5f) / ns); FB[y * W + x] = a * (1.f / ns); } });
}
static V bil(const vector<V>& B, F x, F y) { x = cl(x, 0, W - 1.001f); y = cl(y, 0, H - 1.001f); int a = (int)x, b = (int)y; F fx = x - a, fy = y - b; return mix(mix(B[b * W + a], B[b * W + a + 1], fx), mix(B[(b + 1) * W + a], B[(b + 1) * W + a + 1], fx), fy); }
static void blur(vector<V>& B, F r) { // three box passes ~ gaussian
    if (r < .4f) return; int R = std::max(1, (int)(r * .9f + .5f)); vector<V>& T = TMP;
    for (int p = 0; p < 3; p++) {
        par(H, [&](int y) { V s{0, 0, 0}; auto g = [&](int x) { return B[y * W + std::min(W - 1, std::max(0, x))]; }; for (int x = -R; x <= R; x++) s = s + g(x); for (int x = 0; x < W; x++) { T[y * W + x] = s * (1.f / (2 * R + 1)); s = s + g(x + R + 1) - g(x - R); } });
        par(W, [&](int x) { V s{0, 0, 0}; auto g = [&](int y) { return T[std::min(H - 1, std::max(0, y)) * W + x]; }; for (int y = -R; y <= R; y++) s = s + g(y); for (int y = 0; y < H; y++) { B[y * W + x] = s * (1.f / (2 * R + 1)); s = s + g(y + R + 1) - g(y - R); } });
    }
}
// ---------- water sprites (screen pixels)
static void drop(F x, F y, F r, F st, F al) { // refracting droplet, st = vertical stretch
    int x0 = std::max(0, (int)(x - r - 2)), x1 = std::min(W - 1, (int)(x + r + 2)), y0 = std::max(0, (int)(y - r * st - 2)), y1 = std::min(H - 1, (int)(y + r * st + 2));
    for (int j = y0; j <= y1; j++) for (int i = x0; i <= x1; i++) {
        F px = (i + .5f - x) / r, py = (j + .5f - y) / (r * st), q = sqrtf(px * px + py * py), cov = cl((1 - q) * r + .5f) * al; if (cov <= 0) continue; q = std::min(q, .999f); F nz = sqrtf(1 - q * q);
        V c = bil(FB, x - px * r * 3.2f, y - py * r * 3.2f); F rim = powf(1 - nz, 2.f); c = c * (1.08f - .5f * rim); F h = powf(cl(1 - hypotf(px + .38f, py + .45f) / .42f), 1.6f) * 1.3f + cl(1 - hypotf(px - .3f, py - .55f) / .5f) * .16f; c = c + V{1, 1.02f, 1.05f} * h; FB[j * W + i] = mix(FB[j * W + i], c, cov); }
}
static void streak(F x0, F y0, F x1, F y1, F w, V col, F al) {
    F dx = x1 - x0, dy = y1 - y0, L2 = dx * dx + dy * dy + 1e-6f; int a = std::max(0, (int)(std::min(x0, x1) - w - 1)), b = std::min(W - 1, (int)(std::max(x0, x1) + w + 1)), c = std::max(0, (int)(std::min(y0, y1) - w - 1)), d = std::min(H - 1, (int)(std::max(y0, y1) + w + 1));
    for (int j = c; j <= d; j++) for (int i = a; i <= b; i++) { F t = cl(((i + .5f - x0) * dx + (j + .5f - y0) * dy) / L2), q = hypotf(i + .5f - x0 - dx * t, j + .5f - y0 - dy * t), k = cl(1 - q / w) * al * sinf(PI * cl(t, .04f, .96f)); if (k > 0) FB[j * W + i] = mix(FB[j * W + i], FB[j * W + i] * .55f + col, k); }
}
static void glow(F x, F y, F r, V col, F al, F ring = 0) { int a = std::max(0, (int)(x - r)), b = std::min(W - 1, (int)(x + r)), c = std::max(0, (int)(y - r)), d = std::min(H - 1, (int)(y + r)); for (int j = c; j <= d; j++) for (int i = a; i <= b; i++) { F q = hypotf(i - x, j - y) / r; if (q >= 1) continue; F k = ring > 0 ? expf(-powf((q - ring) / .045f, 2.f)) * (1 - ring) : powf(1 - q, 2.4f); FB[j * W + i] = FB[j * W + i] + col * (k * al); } }
// a repeating drip that hangs, falls under gravity and splashes. Plate coordinates.
static void drip(const Cam& c, F t, F u, F v0, F v1, F per, F ph, F r, int seed) {
    F q = (t + ph * per) / per; int n = (int)floorf(q); F f = (q - n) * per, X, Y, X1, Y1; F ju = u + (rnd(n, seed) - .5f) * .004f; c.fwd(ju, v0, X, Y); c.fwd(ju, v1, X1, Y1); X *= W; X1 *= W; Y *= H; Y1 *= H; r *= c.z; F hang = per * .55f, g = 3200 * c.z;
    if (f < hang) { F k = ss(0, 1, f / hang); drop(X, Y + r * k * .8f, r * (.25f + .75f * k), 1.f + .25f * k, 1); }
    else { F a = f - hang, d = .5f * g * a * a, L = Y1 - Y, tf = sqrtf(2 * L / g); if (a < tf) { F vel = g * a / 30 * .5f; drop(X, Y + r + d, r * .85f, 1.15f + std::min(2.2f, vel / (r * 2.4f)), .92f); } else { F b = a - tf; if (b < .22f) for (int i = 0; i < 7; i++) { F an = -PI * (.12f + .76f * rnd(i, n, seed)), sp = (150 + 230 * rnd(i, n, seed + 1)) * c.z; F x = X1 + cosf(an) * sp * b, y = Y1 + sinf(an) * sp * b + .5f * 1900 * c.z * b * b; drop(x, y, r * (.2f + .2f * rnd(i, seed)), 1, 1 - b / .22f); } } }
}
static inline F ripple(F du, F dv, F age, F spd, F wl) { F q = hypotf(du, dv), fr = age * spd; if (q > fr || age < 0) return 0; F e = expf(-(fr - q) / (wl * 1.6f)) * expf(-age * 2.2f); return sinf((q - fr) / wl * 2 * PI) * e; }

// ---------- shots
struct Shot { string id; int start, n; F T; };
static V wetFlow(const Img* I, F u, F v, F lod, F t, F amt) { // wet plate with slow running-water shimmer
    F a = S(u * 2.1f, v * .7f - t * .16f), b = S(u * 2.6f + .4f, v * .55f - t * .23f); F du = (a - .5f) * .0022f * amt, dv = (b - .5f) * .0036f * amt; V c = tex(I, u + du, v + dv, lod); F sp = powf(cl(a * b * 3.1f - .55f), 4.f); return c + V{.55f, .58f, .62f} * (sp * amt * .9f * lum(c));
}
static V cavity(const Cam& c, F X, F Y, F t, F grow) { // grow 0..1 = how far the leak has spread
    static Img *A = load("cavity_dry"), *B = load("cavity_wet"); F u, v; c.inv(X, Y, u, v); F l = c.lod(A), lb = c.lod(B); F dx = (u - .59f) * .5625f, dy = v - .42f; F ar = dy < 0 ? hypotf(dx * 1.7f, dy * 2.4f) : hypotf(dx * 2.3f, dy * .52f); ar += (N(u * .9f, v * 1.4f) - .5f) * .16f; F m = 1 - ss(grow * .5f - .05f, grow * .5f + .012f, ar); if (m <= 0) return tex(A, u, v, l); V w = wetFlow(B, u, v, lb, t, 1); return mix(tex(A, u, v, l), w, m);
}
static void cavityDrips(const Cam& c, F t) { drip(c, t, .578f, .428f, .905f, .62f, .1f, 5.5f, 1); drip(c, t, .612f, .432f, .9f, .83f, .5f, 4.5f, 2); drip(c, t, .59f, .548f, .905f, .97f, .3f, 4.5f, 3); }

static void s_desert(F t, F T) {
    static Img *A = load("house"), *Z = load("house_z"); F e = ss(-.25f * T, 1.1f * T, t); Cam c; c.D = Z; c.z = mix(1.16f, 1.62f, e); c.cx = mix(.5f, .45f, e); c.cy = mix(.545f, .575f, e); c.k = mix(-.02f, .10f, e); c.sx = mix(.012f, -.012f, e); c = hand(c, t, .7f); F l = c.lod(A);
    shadeAll([&](F X, F Y, F s) { F u, v; c.inv(X, Y, u, v); F q = t + s / 60; F h = .25f + .9f * ss(.70f, .80f, v) + .8f * expf(-powf((v - .5f) / .03f, 2.f)); if (v < .47f) h *= ss(.40f, .47f, v); F a = S(u * 1.4f, v * 6 - q * .55f) - .5f, b = S(u * 1.9f + .3f, v * 7 - q * .7f) - .5f; V o = tex(A, u + a * .0034f * h, v + b * .0030f * h, l); return o * V{1.05f, 1.0f, .95f}; });
}
static void s_wall(F t, F T) {
    static Img *A = load("house"), *St = load("stucco"), *Cz = load("cavity_z"); F e = cl(t / 1.05f); F zz = 1.62f * powf(8.5f, e * e * (1.6f - .6f * e)); auto cam = [&](F tt) { F e = cl(tt / 1.05f); Cam c; c.z = 1.62f * powf(8.5f, e * e * (1.6f - .6f * e)); F w = 1 - 1.62f / c.z; w = cl(w * 1.13f); c.cx = mix(.45f, .335f, w); c.cy = mix(.575f, .601f, w); return c; };
    F hole = ss(.72f, 1.55f, t); F q = cl((t - .7f) / (T - .7f)); Cam v; v.D = Cz; v.z = mix(1.5f, 1.12f, 1 - powf(1 - q, 2.2f)); v.cx = .52f; v.cy = mix(.47f, .52f, q); v.k = mix(.25f, .04f, q); v.sx = mix(-.02f, .02f, q); v = hand(v, t, .6f); F gr = ss(1.0f, T + .5f, t) * 1.05f;
    shadeAll([&](F X, F Y, F s) {
        F dx = (X - .5f) * .5625f, dy = Y - .5f, r = hypotf(dx, dy) + (N(X * .55f, Y) - .5f) * .16f + (N(X * 2.2f + .3f, Y * 4) - .5f) * .035f, R = hole * 1.0f - .06f, th = .020f + .02f * hole; V o{0, 0, 0};
        if (r > R - th || hole <= 0) { Cam c = cam(t + (s - .5f) / 60); F u, w; c.inv(X, Y, u, w); o = tex(A, u, w, c.lod(A)); F k = ss(3.f, 8.f, c.z); if (k > 0) { F su = u * 34, sv = w * 34 / .5625f; V d = tile(St, su, sv, 11 - log2f(c.z * 34 / .53f) - .9f + log2f(2048.f / 1080) * 0), d2 = tile(St, su + .004f, sv + .004f, 11 - log2f(c.z * 34 / .53f) - .9f); F em = (lum(d) - lum(d2)) * 2.2f; o = o * mix(1.f, .45f + .85f * lum(d) / .55f + em, k * .8f); } }
        if (hole > 0 && r < R) { V in = cavity(v, X, Y, t, gr); F sh = 1 - .75f * expf(-(R - th - r) / .05f) * (1 - ss(1.4f, 1.9f, t)); F rim = r - (R - th); if (rim > 0) { F g = rim / th; F n = N(X * 4, Y * 7); o = V{.62f, .57f, .50f} * (.35f + .5f * g + .5f * (n - .5f)); } else o = in * std::max(.1f, sh); }
        return o; }, t < 1.6f ? 6 : 4);
    if (t > 1.25f) cavityDrips(v, t);
}
static void s_xray(F t, F T) {
    static Img *A = load("house"), *B = load("cutaway"), *Z = load("house_z"); F e = ss(-.3f, T, t); Cam c; c.D = Z; c.z = mix(1.72f, 2.05f, e); c.cx = mix(.47f, .455f, e); c.cy = mix(.575f, .578f, e); c.k = .05f * e; c = hand(c, t, .6f); F la = c.lod(A), lb = c.lod(B); F sw = mix(.12f, 1.05f, ss(.05f, 1.0f, t));
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); F ed = u + (v - .55f) * .25f; F m = 1 - ss(sw - .004f, sw + .004f, ed); V o = m <= 0 ? tex(A, u, v, la) : m >= 1 ? tex(B, u, v, lb) : mix(tex(A, u, v, la), tex(B, u, v, lb), m); F g = expf(-fabsf(ed - sw) / .006f) * ss(.44f, .47f, v) * (1 - ss(.70f, .73f, v)) * (sw < 1.04f); o = o * mix(1.f, .74f, ss(.7f, 1.2f, t)); return o + V{.25f, .6f, 1.f} * (g * .9f); });
    static const F P[4][2] = {{.366f, .597f}, {.512f, .512f}, {.40f, .478f}, {.47f, .682f}};
    for (int i = 0; i < 4; i++) { F a = t - (.85f + i * .2f); if (a < 0) continue; F X, Y; c.fwd(P[i][0], P[i][1], X, Y); F k = ss(0, .2f, a); glow(X * W, Y * H, 120, {.10f, .42f, 1.f}, .95f * k); glow(X * W, Y * H, 26, {.7f, .9f, 1.f}, 1.1f * k); F p = fmodf(a, 1.1f) / 1.1f; glow(X * W, Y * H, 170, {.25f, .6f, 1.f}, .8f, .08f + .85f * p); }
}
static void s_slab(F t, F T) {
    static Img *A = load("slab_dry"), *B = load("slab_wet"); Cam c; F e = ss(-.2f, T, t); c.z = mix(1.12f, 1.42f, e); c.cx = .5f; c.cy = mix(.55f, .585f, e); c = hand(c, t, .5f); F la = c.lod(A), lb = c.lod(B); F g = ss(-.1f, T * 1.05f, t);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); F dx = (u - .507f) * .5625f, dy = v - .598f; F ar = dy < 0 ? hypotf(dx * .55f, dy * .62f) : hypotf(dx * 1.6f, dy * .9f); ar += (N(u * 1.1f, v * 1.9f) - .5f) * .12f; F m = 1 - ss(g * .34f - .03f, g * .34f + .01f, ar); m = std::max(m, 1 - ss(.018f, .024f, hypotf(dx, dy))); if (m <= 0) return tex(A, u, v, la); V w = wetFlow(B, u, v, lb, t, dy > -.1f ? .8f : 0); if (dy > .06f || dy < -.09f) w = w * .82f; return mix(tex(A, u, v, la), w, m); });
    F X, Y; c.fwd(.509f, .598f, X, Y); X *= W; Y *= H;
    for (int i = 0; i < 150; i++) { F life = .26f + .2f * rnd(i, 3), ph = rnd(i, 4) * life, q = (t + ph) / life; int n = (int)q; F a = (q - n) * life, an = -PI / 2 + (rnd(i, n, 5) - .5f) * 1.15f, sp = (330 + 380 * rnd(i, n, 6)) * c.z; auto P = [&](F b, F& x, F& y) { x = X + cosf(an) * sp * b; y = Y + sinf(an) * sp * b + .5f * 2300 * c.z * b * b; }; F x0, y0, x1, y1; P(a, x0, y0); P(a + .014f, x1, y1); F f = (1 - a / life); if (i % 5 == 0) drop(x1, y1, (1.8f + 2.6f * rnd(i, 8)) * c.z, 1.3f, .9f * f); else streak(x0, y0, x1, y1, (1.1f + 1.4f * rnd(i, 9)) * c.z, {.42f, .45f, .48f}, .75f * f); }
}
static void s_ac(F t, F T) {
    static Img *A = load("attic_dry"), *B = load("attic_wet"), *Z = load("attic_z"); Cam c; F e = ss(-.2f, T, t); c.D = Z; c.z = mix(1.25f, 1.55f, e); c.cx = mix(.42f, .40f, e); c.cy = mix(.60f, .655f, e); c.k = .03f * e; c.sx = mix(-.004f, .004f, e); c = hand(c, t, .6f); F la = c.lod(A), lb = c.lod(B);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); F pan = ss(.0f, .45f, t), dx = (u - .42f) * .5625f, dy = v - .80f; F ar = hypotf(dx, dy) + (N(u * 1.3f, v * 2.1f) - .5f) * .1f; F fl = ss(.35f, T, t) * .3f; F edge = .70f - (u - .15f) * .238f; F m = v < edge + .012f ? pan : 1 - ss(fl - .03f, fl + .01f, ar); if (m <= 0) return tex(A, u, v, la);
        F du = 0; for (int i = 0; i < 3; i++) { F per = .7f + .2f * i, a = fmodf(t + i * .31f, per); du += ripple((u - (.38f + .07f * i)) * .5625f, (v - (.795f + .012f * i)) * 1.7f, a, .13f, .012f); } F wv = (S(u * 3, v * 3 - t * .12f) - .5f) * ss(.76f, .80f, v) * (1 - ss(fl - .03f, fl + .01f, ar)); V w = tex(B, u + du * .004f + wv * .0025f, v + du * .005f + wv * .003f, lb); w = w + V{.5f, .42f, .3f} * (cl(du) * .16f); return mix(tex(A, u, v, la), w, m); });
    if (t > .3f) for (int i = 0; i < 5; i++) { F u = .19f + i * .072f; drip(c, t, u, .712f - (u - .15f) * .238f, .80f + .012f * (i % 3), .42f + .09f * (i % 3), i * .37f, 4.6f, 20 + i); }
}
static void s_cooler(F t, F T) {
    static Img *A = load("cooler_dry"), *B = load("cooler_wet"), *Z = load("cooler_z"); Cam c; F e = ss(-.2f, T, t); c.D = Z; c.z = mix(1.12f, 1.62f, e); c.cx = mix(.5f, .47f, e); c.cy = mix(.56f, .70f, e); c.k = .12f * e; c.sx = mix(.02f, -.02f, e); c = hand(c, t, .7f); F la = c.lod(A), lb = c.lod(B);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); F dx = (u - .42f) * .5625f, dy = (v - .83f) * 1.5f, ar = hypotf(dx, dy) + (N(u * 1.2f, v * 2.3f) - .5f) * .13f, g = ss(-.15f, T, t) * .36f; F m = v < .70f ? ss(0, .3f, t) * ss(.60f, .64f, v) : 1 - ss(g - .03f, g + .008f, ar); if (m <= 0) return tex(A, u, v, la); F du = 0; for (int i = 0; i < 3; i++) { F per = .55f + .17f * i, a = fmodf(t + i * .4f, per); du += ripple((u - (.34f + .1f * i)) * .5625f, (v - .845f) * 2.4f, a, .14f, .013f); } V w = tex(B, u + du * .004f, v + du * .006f, lb); w = w + V{.8f, .85f, .9f} * (cl(du) * .14f); return mix(tex(A, u, v, la), w, m); });
    for (int i = 0; i < 4; i++) drip(c, t, .33f + i * .06f, .640f + .003f * i, .835f + .01f * (i % 2), .40f + .11f * (i % 3), i * .29f, 5.2f, 40 + i);
}
static void s_monsoon(F t, F T) {
    static Img *A = load("roof_dry"), *B = load("roof_wet"); Cam c; F e = ss(-.2f, T, t); c.z = mix(1.1f, 1.7f, e); c.cx = mix(.5f, .52f, e); c.cy = mix(.5f, .665f, e); c = hand(c, t, .9f); F la = c.lod(A), lb = c.lod(B); F g = ss(-.25f, .95f, t);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); F sc = 1 / std::max(.12f, (v - .27f) * 1.7f); F n = .55f * N(u * 1.7f * sc, v * 2.2f * sc) + .45f * S(u * 2.2f * sc, v * 2.8f * sc); F m = v < .31f ? g : ss(1 - g * 1.25f - .05f, 1 - g * 1.25f + .10f, n); V a = tex(A, u, v, la); if (m <= 0) return a; F fl = (S(u * 3.f * sc * .5f, v * 1.6f - t * .55f) - .5f) * cl(powf(cl((v - .33f) * 1.9f), 1.3f)); V w = tex(B, u + fl * .0025f, v + fl * .006f, lb); F sp = powf(cl(S(u * 2.3f, v * 1.9f - t * .9f) * S(u * 3.1f + .2f, v * 2.3f - t * .7f) * 3 - .5f), 3.f) * (v > .33f); w = w + V{.6f, .66f, .74f} * (sp * .4f * lum(w) * 3); return mix(a, w, m); });
    F den = ss(-.1f, .6f, t); int fr = (int)(t * 30 + .5f);
    for (int L = 0; L < 3; L++) { int cnt = (int)((L == 0 ? 420 : L == 1 ? 190 : 46) * den); F len = L == 0 ? 46 : L == 1 ? 95 : 190, wd = L == 0 ? .8f : L == 1 ? 1.3f : 2.4f; for (int i = 0; i < cnt; i++) { F x = rnd(i, fr, L) * (W + 200) - 100, y = rnd(i, fr, L + 9) * (H + 300) - 200; streak(x, y, x - len * .13f, y + len, wd, {.34f, .37f, .41f}, L == 0 ? .28f : L == 1 ? .36f : .30f); } }
    for (int i = 0; i < 46; i++) { F per = .24f, q = t / per + rnd(i, 77); int n = (int)q; F a = (q - n) * per, v = mix(.40f, .98f, rnd(i, n, 78)), u = rnd(i, n, 79), X, Y; c.fwd(u, v, X, Y); X *= W; Y *= H; F s = (v - .25f) * 1.7f * c.z; for (int k = 0; k < 5; k++) { F an = -PI * (.15f + .7f * rnd(k, i, n)), sp = 170 * s * (.5f + rnd(k, i, n + 5)); F x = X + cosf(an) * sp * a, y = Y + sinf(an) * sp * a + 900 * s * a * a; drop(x, y, 2.1f * s, 1, den * (1 - a / per)); } }
    for (int i = 0; i < 6; i++) drip(c, t, .478f + .014f * i, .69f + .004f * i, .755f, .22f + .05f * (i % 3), i * .3f, 4.2f, 60 + i);
}
static void s_split(F t, F T) {
    static Img *A = load("patio_dry"), *B = load("patio_wet"), *Cz = load("cavity_z"); F e = t / T; Cam p; p.z = 1.10f + .06f * e; p.cx = .5f; p.cy = .475f; F la = p.lod(A), lb = p.lod(B); F dry = ss(.35f, 2.35f, t);
    Cam c; c.D = Cz; c.z = mix(1.30f, 1.42f, e); c.cx = .55f; c.cy = .56f; c.sx = mix(-.015f, .015f, e); F dv = .5f; c = hand(c, t, .4f);
    shadeAll([&](F X, F Y, F) { if (Y < dv) { F u, v; p.inv(X, Y + .25f, u, v); F wob = S(u * 2 + t * .02f, v * 3 + t * .03f) - .5f; F dx = (u - .50f) * .5625f, dy = (v - .505f) * 1.75f, ar = hypotf(dx, dy) / .27f + (N(u * .9f, v * 1.6f) - .5f) * .45f; F R = 1.35f * (1 - dry) - .15f * dry; F m = 1 - ss(R - .02f, R + .05f, ar), da = 1 - ss(R + .02f, R + .30f, ar); V a = tex(A, u, v, la) * V{1.05f, 1.02f, .97f}; V b = tex(B, u + wob * .002f, v + wob * .003f, lb); da *= ss(.02f, .2f, dry) * (1 - ss(.85f, 1, dry)) * ss(1.45f, 1.1f, 1.f + (ar > 1.15f)); a = a * mix(1.f, .68f, da * .8f * (ar < 1.15f)); return mix(a, b, m); }
        return cavity(c, X, Y - .25f, t + 3, 1.1f); });
    // drips are drawn in the lower pane only
    vector<V> top(FB.begin(), FB.begin() + (size_t)(H / 2) * W); Cam q = c; q.cy -= .25f / q.z; cavityDrips(q, t); std::copy(top.begin(), top.end(), FB.begin());
    for (int y = H / 2 - 4; y < H / 2 + 4; y++) for (int x = 0; x < W; x++) FB[y * W + x] = {.92f, .92f, .92f};
}
static V macroGrow(const Cam& c, F X, F Y, F g, F t) {
    static Img *A = load("macro_clean"), *B = load("macro"), *G = load("macro_g"); F u, v; c.inv(X, Y, u, v); F k = mono(G, u, v) + (N(u * 5, v * 5) - .5f) * .10f; F th = 1.04f - g * .98f; F m = ss(th - .02f, th + .035f, k), halo = ss(th - .10f, th, k) * (1 - m); V a = tex(A, u, v, c.lod(A)); F wetn = S(u * 3 + t * .01f, v * 3); a = a * .82f + V{.5f, .5f, .5f} * (powf(cl(wetn * 1.5f - .55f), 6.f) * .15f); if (halo > 0) a = mix(a, sat(a, .5f) * .8f + V{.05f, .055f, .045f}, halo * .75f); if (m <= 0) return a; V b = tex(B, u, v, c.lod(B)); return mix(a, b, m);
}
static void s_paper(F t, F T, F cx, F cy, F z0, F z1) { Cam c; c.ax = .5625f; F e = ss(-.2f, T, t); c.z = mix(z0, z1, e); c.cx = cx; c.cy = cy; c = hand(c, t, .6f); F g = powf(cl((t + .1f) / (T * .97f)), .8f); shadeAll([&](F X, F Y, F) { return macroGrow(c, X, Y, g, t) * 1.12f; }); }
static void s_hall(F t, F T) {
    static Img *A = load("hall"), *Z = load("hall_z"); Cam c; F e = ss(-.2f, T, t); c.D = Z; c.z = mix(1.08f, 1.24f, e); c.cx = mix(.5f, .485f, e); c.cy = mix(.5f, .53f, e); c.k = mix(0, .20f, e); c = hand(c, t, .8f); F l = c.lod(A);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V o = tex(A, u, v, l); F bx = .30f - (v - .62f) * .80f; F w1 = N(u * .7f + t * .012f, v * .5f + t * .055f), w2 = N(u * 1.1f + w1 * .35f, v * .8f + t * .09f + w1 * .3f); F ms = expf(-powf((u - bx - .03f) / .13f, 2.f)) * ss(.60f, .72f, v) * (1 - ss(.93f, 1.f, v)); F a = ms * powf(cl(w2 * 1.9f - .55f), 1.5f) * ss(.2f, 1.2f, t) * .42f; return mix(o * 1.12f, V{.42f, .45f, .30f}, a); });
}
static void s_dry(F t, F T) {
    static Img *A = load("drying"), *Z = load("drying_z"); Cam c; F e = ss(-.2f, T, t); c.D = Z; c.z = mix(1.12f, 1.34f, e); c.cx = mix(.52f, .56f, e); c.cy = mix(.55f, .60f, e); c.k = .08f * e; c.sx = mix(.02f, -.02f, e); c = hand(c, t, .7f); F l = c.lod(A); F g = ss(.9f, T * .95f, t);
    shadeAll([&](F X, F Y, F s) { F u, v; c.inv(X, Y, u, v); V o; F fx = (u - .752f) * .5625f / .036f, fy = (v - .745f) / .047f, q = hypotf(fx, fy); if (q < 1) { F an = (t + s / 45) * 21, ca = cosf(an), sa = sinf(an); V st = tex(A, u, v, l); F bl = .5f + .5f * sinf(7 * atan2f(fy, fx) - an * 3 + q * 2.2f); o = st * mix(1.f, .72f + .55f * bl, ss(.18f, .35f, q) * (1 - ss(.85f, 1, q))); (void)ca; (void)sa; } else o = tex(A, u, v, l);
        F wl = .575f + (u - .2f) * .055f; F dx = (u - .74f) * .5625f, dy = v - .66f; F ar = hypotf(dx * .9f, dy) + (N(u * 1.1f, v * 1.9f) - .5f) * .16f; F wet = ss(wl - .13f, wl + .02f, v) * (1 - ss(.80f, .92f, v)) * ss(.06f, .22f, u) * ss(g * .62f - .05f, g * .62f + .04f, ar + .02f); F obj = 1 - ss(.9f, 1.1f, hypotf((u - .70f) / .155f, (v - .735f) / .085f)); wet *= (1 - obj); if (wet > 0) { V d = sat(o, 1.18f) * V{.50f, .47f, .44f}; F sh = powf(cl(N(u * 1.3f + .2f, v * 3) * 1.5f - .5f), 3.f) * (v > .70f); o = mix(o, d + V{.55f, .58f, .6f} * (sh * .35f), wet * .85f); } return o * 1.06f; });
    for (int i = 0; i < 60; i++) { F life = 1.1f, q = t / life + rnd(i, 1); int n = (int)q; F a = q - n; F u = .66f - a * (.45f + .3f * rnd(i, n)), v = .735f - a * .05f + (rnd(i, n, 2) - .5f) * .16f + .015f * sinf(a * 9 + i), X, Y; c.fwd(u, v, X, Y); F r = 1.2f + 2.2f * rnd(i, 3); glow(X * W, Y * H, r * 3, {1, .98f, .94f}, .22f * sinf(PI * a)); }
}
static void s_end(F t, F T, const char* n, const char* z, F cy) { Img *A = load(n), *Z = load(z); Cam c; c.D = Z; c.z = 1.2f + .03f * t; c.cy = cy; F l = c.lod(A) + 2.2f; shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V o = sat(tex(A, u, v, l), .8f); return o * V{.23f, .27f, .36f}; }, 2); blur(FB, 9); (void)T; }

// ---- video 2
static F inBox(F u, F v, const F (*P)[2], int n) { F d = 1e9f; for (int i = 0; i < n; i++) { const F *a = P[i], *b = P[(i + 1) % n]; F ex = b[0] - a[0], ey = b[1] - a[1], L = hypotf(ex, ey); d = std::min(d, ((u - a[0]) * ey - (v - a[1]) * ex) / -L); } return d; }
static V closetPix(F u, F v, F l, F lo, F slide) { // boxes slide apart to uncover the corner
    static Img *A = load("closet"), *B = load("closet_open"); static const F L[6][2] = {{-.2f, .555f}, {.125f, .548f}, {.215f, .612f}, {.243f, .797f}, {.12f, .826f}, {-.2f, .885f}}, R[5][2] = {{.725f, .655f}, {.93f, .583f}, {1.2f, .57f}, {1.2f, .97f}, {.732f, .807f}}; V o = tex(B, u, v, lo);
    F ul = u + slide, ur = u - slide; F sh = ss(-.05f, .0f, inBox(ul - .02f, v - .012f, L, 6)), sr = ss(-.05f, .0f, inBox(ur + .02f, v - .012f, R, 5)); o = o * (1 - .35f * std::max(sh, sr) * ss(0, .06f, slide)); F ml = ss(-.003f, .003f, inBox(ul, v, L, 6)), mr = ss(-.003f, .003f, inBox(ur, v, R, 5)); if (slide < .002f) return tex(A, u, v, l); if (ml > 0 && ul > 0) o = mix(o, tex(A, ul, v, l), ml); if (mr > 0 && ur < 1) o = mix(o, tex(A, ur, v, l), mr); return o;
}
static V torch(V o, F X, F Y, F lx, F ly, F amb, F pw) { F d = hypotf((X - lx) * .5625f, Y - ly); F b = expf(-powf(d / .17f, 2.f)) * 1.0f + expf(-powf(d / .33f, 2.f)) * .45f; b *= .94f + .06f * cosf(d * 60); return o * (V{.55f, .66f, .9f} * amb + V{1.f, .97f, .90f} * (b * pw)); }
static void s_hook(F t, F T, F t0) { // also the phone-camera shot (t0 = time already elapsed)
    static Img *A = load("closet"), *B = load("closet_open"); F q = t + t0; Cam c; F e = ss(.2f, 5.4f, q); c.z = mix(1.12f, 2.7f, e); c.cx = mix(.5f, .475f, e); c.cy = mix(.60f, .525f, e); c = hand(c, q, 2.4f); F la = c.lod(A), lb = c.lod(B), sl = .30f * ss(.15f, 1.35f, q); F lx = .5f + .32f * (1 - ss(.0f, .75f, q)) + .02f * sinf(q * 1.7f), ly = mix(.40f, .5f, ss(0, .7f, q)) + .012f * sinf(q * 2.3f); F X0, Y0; c.fwd(.47f, .52f, X0, Y0); lx += (X0 - .5f) * .8f; ly += (Y0 - .5f) * .8f; F on = ss(.02f, .16f, q);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); return torch(closetPix(u, v, la, lb, sl), X, Y, lx, ly, mix(.30f, .24f, on), 1.15f * on); });
    if (t0 > 0) { F f = 0; f = 17 * powf(sinf(PI * cl((t - .15f) / .8f)), 2.f) + 12 * powf(sinf(PI * cl((t - 1.35f) / .7f)), 2.f) + 6 * powf(sinf(PI * cl((t - 2.35f) / .5f)), 2.f); blur(FB, f); } (void)T;
}
static void s_dive(F t, F T) { // closet patch -> close-up -> paper fibres -> microscope
    static Img *B = load("closet_open"), *M = load("moldA"), *X_ = load("macro"), *U = load("micro"), *Uz = load("micro_z"); F a = .85f, b = 1.75f, d = 2.7f; F fa = ss(a - .3f, a + .1f, t), fb = ss(b - .3f, b + .1f, t), fc = ss(d - .35f, d + .15f, t); F r = 1.45f;
    auto z = [&](F t0, F z0, F tt) { return z0 * expf((tt - t0) * r); }; F e = 1 - powf(1 - cl((t - d + .35f) / (T - d + .35f)), 3.f);
    shadeAll([&](F X, F Y, F s) { F tt = t + (s - .5f) / 45; V o{0, 0, 0}; F u, v; if (fa < 1) { Cam c; c.z = 2.7f * expf(tt * r); c.cx = .455f; c.cy = .522f; c.inv(X, Y, u, v); o = torch(tex(B, u, v, c.lod(B)), X, Y, .5f, .5f, .24f, 1.15f); } if (fa > 0 && fb < 1) { Cam c; c.ax = .5625f; c.z = z(a, 1.75f, tt); c.cx = .50f; c.cy = .5f; c.inv(X, Y, u, v); o = mix(o, tex(M, u, v, c.lod(M)) * .9f, fa); } if (fb > 0 && fc < 1) { Cam c; c.ax = .5625f; c.z = z(b, 1.3f, tt); c.cx = .24f; c.cy = .36f; c.inv(X, Y, u, v); o = mix(o, tex(X_, u, v, c.lod(X_)) * 1.1f, fb); } if (fc > 0) { Cam c; c.D = Uz; c.z = mix(1.9f, 1.10f, e); c.cy = mix(.42f, .47f, e); c.cx = .5f; c.sx = mix(-.03f, .03f, cl((tt - d) / (T - d))); c.k = .1f; c.inv(X, Y, u, v); o = mix(o, tex(U, u, v, c.lod(U)) * 1.12f, fc); } return o; }, 6);
    if (t > d - .1f) for (int i = 0; i < 26; i++) { F x = fmodf(rnd(i, 1) + t * .02f * (rnd(i, 2) - .5f) + 1, 1.f) * W, y = fmodf(rnd(i, 3) - t * .03f * (.4f + rnd(i, 4)) + 2, 1.f) * H, q = 4 + 16 * rnd(i, 5); glow(x, y, q, {.7f, .68f, .55f}, .10f * fc); }
}
static Img* MM(int i) { static Img* m[3] = {load("moldA"), load("moldB"), load("moldC")}; return m[i]; }
static void s_three(F t, F T, bool merge) { // three drywall samples on a workbench
    static Img *Wd = load("bench"); (void)MM(0); F g = merge ? ss(.9f, 2.0f, t) : 0; F ap[3]; F px[3], py[3], rt[3]; for (int i = 0; i < 3; i++) { F a = merge ? 1 : 1 - powf(1 - cl((t - i * .16f) / .45f), 3.f); ap[i] = a; F sy[3] = {.185f, .395f, .605f}, sx[3] = {.40f, .60f, .42f}, r0[3] = {-.05f, .045f, -.03f}; px[i] = mix(sx[i], .5f + (i - 1) * .035f, g); py[i] = mix(sy[i], .47f + (i - 1) * .022f, g); rt[i] = mix(r0[i], (i - 1) * .06f, g); if (!merge) px[i] += (i % 2 ? 1 : -1) * (1 - a) * .9f; }
    F hs_ = mix(.20f, .285f, g); // half size, fraction of width/.5625
    F zz = 1.03f + .012f * t;
    shadeAll([&](F X, F Y, F) { X = .5f + (X - .5f) / zz; Y = .5f + (Y - .5f) / zz; V o = tex(Wd, .5f + (X - .5f) * .5625f * 1.2f, .5f + (Y - .5f) * 1.2f * .8f, log2f(Wd->w * .5625f * 1.2f / W) - .5f); o = sat(o, .72f) * (.42f + .30f * (1 - Y) + .15f * (1 - X)); for (int i = 0; i < 3; i++) { F dx = (X - px[i]) * .5625f, dy = Y - py[i], ca = cosf(rt[i]), sa = sinf(rt[i]); F h = hs_ * .5625f; auto box = [&](F ox, F oy, F& u, F& v) { F x = dx - ox, y = dy - oy; u = (x * ca + y * sa) / h; v = (-x * sa + y * ca) / h; }; F u, v; box(.006f, .009f, u, v); F q = hypotf(std::max(0.f, fabsf(u) - .93f), std::max(0.f, fabsf(v) - .93f)); o = o * (1 - .62f * (1 - ss(0, .16f, q))); box(0, .0045f, u, v); F ed = (N(u * .8f + i * .3f, v * .8f) - .5f) * .035f; if (std::max(fabsf(u), fabsf(v)) + ed < 1) { V k = V{.60f, .585f, .56f} * (.62f + .5f * N(u * 3, v * 3)); o = k; } box(0, 0, u, v); F md = std::max(fabsf(u), fabsf(v)) + ed; if (md < 1) { V p = tex(MM(i), .5f + u * .41f, .5f + v * .41f, log2f(2048 * .41f / (h * H)) - .5f); p = p * (.80f + .14f * (1 - Y) + .05f * (1 - X)); if (md > .985f) p = V{.42f, .33f, .25f}; o = p; } } return o; });
    (void)T; (void)ap;
}
static void s_air(F t, F T) {
    static Img *A = load("living"), *Z = load("living_z"); Cam c; F e = ss(-.2f, T, t); c.D = Z; c.z = mix(1.1f, 1.26f, e); c.cx = mix(.52f, .50f, e); c.cy = mix(.5f, .48f, e); c.k = .08f * e; c.sx = mix(.02f, -.02f, e); c = hand(c, t, .7f); F l = c.lod(A);
    auto beam = [](F u, F v) { F a = v - (.30f + (u - .30f) * .33f), b = v - (.47f + (u - .30f) * .75f); return ss(-.03f, .05f, a) * (1 - ss(-.06f, .04f, b)) * ss(.27f, .34f, u) * (1 - ss(.75f, 1.05f, u)); };
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V o = tex(A, u, v, l) * 1.35f; F b = beam(u, v); F n = N(u * .6f - t * .012f, v * .8f + t * .01f); return o + V{1.f, .74f, .42f} * (b * (.05f + .16f * powf(n, 2.f))); });
    for (int i = 0; i < 420; i++) { F u = .27f + fmodf(rnd(i, 1) * .75f + t * (.012f + .02f * rnd(i, 2)), .75f), v = .25f + .6f * rnd(i, 3) + .018f * sinf(t * (.5f + rnd(i, 4)) + i) - .008f * t; F b = beam(u, v); if (b < .05f) continue; F X, Y; c.fwd(u, v, X, Y); F r = 1.6f + 5.5f * powf(rnd(i, 5), 4.f), tw = .55f + .45f * sinf(t * (1.5f + 3 * rnd(i, 6)) + i * 2.1f); glow(X * W, Y * H, r * 2.2f, {1.f, .82f, .55f}, b * tw * (r > 4 ? .35f : .9f)); }
}
static V ruler(F x, F y) { /* x inches, y 0..1 across blade */ F fx = x - floorf(x); V o{.86f, .62f, .06f}; o = o * (.86f + .28f * sinf(PI * y)); auto tick = [&](F per, F len, F w) { F f = fabsf(x / per - roundf(x / per)) * per; return f < w && y < len; }; if (tick(1, .62f, .035f) || tick(.5f, .45f, .025f) || tick(.25f, .3f, .02f) || tick(.125f, .2f, .014f)) o = {.03f, .03f, .03f}; (void)fx; return o; }
static void s_ask(F t, F T) {
    static Img* B = load("closet_open"); Cam c; F e = ss(-.2f, T, t); c.z = mix(1.45f, 1.75f, e); c.cx = .47f; c.cy = mix(.50f, .53f, e); c = hand(c, t, .7f); F l = c.lod(B); F dr = ss(1.6f, 2.6f, t), tp = 1 - powf(1 - cl((t - 3.55f) / .7f), 3.f);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V o = tex(B, u, v, l); F y = (v - .625f + (u - .27f) * .118f * 0) / .0135f; /* moisture trail down the corner */ F dx = (u - .610f) * .5625f, a = ss(.02f, .0f, fabsf(dx) - .012f * N(v * 1.5f, .3f)) * (1 - ss(-.05f, .02f, v - mix(.05f, .60f, dr))) * ss(.0f, .08f, v); if (a > 0) { V w = sat(o, 1.3f) * V{.70f, .66f, .60f}; F s = powf(cl(S(u * 5, v * 1.6f - t * .35f) * 1.7f - .7f), 3.f); o = mix(o, w + V{.6f, .62f, .65f} * s * .35f, a * .85f); }
        F x0 = .235f, x1 = x0 + (.712f - x0) * tp; F yy = (v - .612f) / .0145f; if (tp > 0) { F sh = ss(-.25f, .1f, yy - .1f) * (1 - ss(1.1f, 1.8f, yy)) * (u > x0 && u < x1 + .006f); o = o * (1 - .45f * sh); if (yy > 0 && yy < 1 && u > x0 && u < x1) o = ruler((u - x0) / (.712f - x0) * 24, yy) * .92f; if (u >= x1 && u < x1 + .007f && yy > -.15f && yy < 1.15f) o = {.45f, .46f, .47f}; } (void)y; return o; });
}
static V wallMold(V o, Img* M, Img* G, F u, F v, F cu, F cv, F hs, F g, F lod) { F a = (u - cu) * .5625f / hs * .5f + .5f, b = (v - cv) / hs * .5f + .5f; if (a <= 0 || a >= 1 || b <= 0 || b >= 1 || g <= 0) return o; F k = mono(G, a, b) + (N(a * 4, b * 4) - .5f) * .12f, th = 1.05f - g * 1.12f; F m = ss(th - .03f, th + .15f, k); if (m <= 0) return o; V r = tex(M, a, b, lod); return o * mix(V{1, 1, 1}, r, m); }
static void s_size(F t, F T) { // 36 x 36 inch square, scaled from the outlet cover (4.5 in) in the photo
    static Img *A = load("wallclean"), *M = load("moldA_m"), *G = load("moldA_g"), *M2 = load("moldB_m"), *G2 = load("moldB_g"); Cam c; F e = ss(0, T, t); c.z = mix(1.10f, 1.06f, e); c.cx = .5f; c.cy = .5f; c = hand(c, t, .4f); F l = c.lod(A); const F s = .1845f, cu = .5f, cv = .49f; /* half side in height units */
    F g1 = mix(.55f, .75f, ss(0, 2.f, t)), big = ss(4.85f, 6.7f, t); F dl = ss(.25f, 1.45f, t) * 4;
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V o = tex(A, u, v, l) * 1.12f; F hs = .115f; o = wallMold(o, M, G, u, v, cu, cv + .005f, hs, g1, log2f(2048 / (hs * 2 * H * c.z)) - .5f); if (big > 0) { o = wallMold(o, M2, G2, u, v, cu - .03f, cv, .30f, big * .95f, log2f(2048 / (.6f * H * c.z)) - .5f); o = wallMold(o, M, G, u, v, cu + .07f, cv - .05f, .235f, big, log2f(2048 / (.47f * H * c.z)) - .5f); }
        F x = (u - cu) * .5625f, y = v - cv, w = .0052f, wn = (N(u * 3, v * 5) - .5f) * .0012f; auto strip = [&](F along, F across, F q) { F a = (along + s) / (2 * s); if (a < -.02f || a > q * 1.04f - .02f) return 0.f; return 1 - ss(w - .0006f, w + .0006f, fabsf(across + wn)); }; F m = std::max(std::max(strip(x, y + s, cl(dl)), strip(y, x - s, cl(dl - 1))), std::max(strip(-x, y - s, cl(dl - 2)), strip(-y, x + s, cl(dl - 3)))); if (m > 0) { F tx = .80f + .4f * N(u * 7, v * 12); o = mix(o, V{.035f, .20f, .52f} * (tx * (.5f + lum(o))), m); } return o; });
}
static void s_paint(F t, F T) {
    static Img *A = load("wallclean"), *M = load("moldA_m"), *G = load("moldA_g"), *Ro = load("roller"); Cam c; c.z = 1.22f + .02f * t; c.cx = .5f; c.cy = .52f; F l = c.lod(A); F hs = .20f; const F tp = 1.25f; // three passes of the roller
    F q = cl(t / tp) * 3; int st = std::min(2, (int)q); F f = q - st; F xc[3] = {.27f, .5f, .73f}; auto py = [&](F f) { return mix(.20f, .78f, .5f - .5f * cosf(PI * f)); }; F ry = st % 2 ? .98f - py(f) : py(f); F bl = ss(1.45f, T + .1f, t);
    shadeAll([&](F X, F Y, F) { F u, v; c.inv(X, Y, u, v); V w = tex(A, u, v, l) * 1.1f, o = wallMold(w, M, G, u, v, .5f, .5f, hs, 1, log2f(2048 / (hs * 2 * H * c.z)) - .5f); F pm = 0; for (int i = 0; i <= st; i++) { F e = (N(u * .6f + i * .3f, v * 3) - .5f) * .014f, in = 1 - ss(.128f, .134f, fabsf(u - xc[i]) + e); F yy = i < st || t >= tp ? 1 : i % 2 ? ss(ry - .004f, ry + .004f, v) : 1 - ss(ry - .004f, ry + .004f, v); in *= yy * ss(.215f, .225f, v + e) * (1 - ss(.755f, .765f, v + e)); pm = std::max(pm, in); } if (pm > 0) { F tx = .97f + .035f * (N(u * 2.3f, v * 3.7f) - .5f) + .03f * (S(u * 1.5f, v * .1f) - .5f); V p = w * V{1.05f, 1.045f, 1.03f} * tx; V b = wallMold(p, M, G, u, v, .5f, .5f, hs, .15f + bl * .85f, 1.6f + 1.5f * (1 - bl)); p = mix(p, b * V{1.f, .97f, .90f}, bl * .72f); o = mix(o, p, pm); } return o; });
    F X, Y; if (t < tp + .35f) { F off = ss(tp, tp + .3f, t) * 1.2f; c.fwd(xc[st], ry, X, Y); X = X * W; Y = (Y + off) * H; F sz = .256f * c.z * W / .60f; F ox = X - sz * .485f, oy = Y - sz * .115f; for (int j = std::max(0, (int)oy); j < std::min(H, (int)(oy + sz)); j++) for (int i = std::max(0, (int)ox); i < std::min(W, (int)(ox + sz)); i++) { int a = (int)((i - ox) / sz * 1024), b = (int)((j - oy) / sz * 1024); if (a < 0 || b < 0 || a > 1023 || b > 1023) continue; const uint8_t* p = &Ro->m[0][((size_t)b * 1024 + a) * 4]; F al = p[3] / 255.f; int a2 = std::max(0, a - 22), b2 = std::max(0, b - 26); F sh = Ro->m[0][((size_t)b2 * 1024 + a2) * 4 + 3] / 255.f * .35f; FB[j * W + i] = mix(FB[j * W + i] * (1 - sh), V{LIN[p[0]], LIN[p[1]], LIN[p[2]]} * .92f, al); } }
}

// ---------- finishing: bloom, vignette, grain
static void finish(int f, F expo) {
    static vector<V> B(W* H); int w = W / 4, h = H / 4; static vector<V> s(W / 4 * (H / 4)), q(W / 4 * (H / 4)); par(h, [&](int y) { for (int x = 0; x < w; x++) { V a{0, 0, 0}; for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) a = a + FB[(y * 4 + j) * W + x * 4 + i]; a = a * (1 / 16.f); F l = lum(a), k = cl((l - .62f) / .5f); s[y * w + x] = a * k; } });
    int R = 9; for (int p = 0; p < 2; p++) { par(h, [&](int y) { for (int x = 0; x < w; x++) { V a{0, 0, 0}; for (int i = -R; i <= R; i++) a = a + s[y * w + std::min(w - 1, std::max(0, x + i))]; q[y * w + x] = a * (1.f / (2 * R + 1)); } }); par(h, [&](int y) { for (int x = 0; x < w; x++) { V a{0, 0, 0}; for (int i = -R; i <= R; i++) a = a + q[std::min(h - 1, std::max(0, y + i)) * w + x]; s[y * w + x] = a * (1.f / (2 * R + 1)); } }); }
    par(H, [&](int y) { for (int x = 0; x < W; x++) { F bx = cl(x / 4.f - .375f, 0, w - 1.01f), by = cl(y / 4.f - .375f, 0, h - 1.01f); int a = (int)bx, b = (int)by; F fx = bx - a, fy = by - b; V bl = mix(mix(s[b * w + a], s[b * w + a + 1], fx), mix(s[(b + 1) * w + a], s[(b + 1) * w + a + 1], fx), fy); V c = FB[y * W + x] * expo + bl * .14f; F dx = (x + .5f) / W - .5f, dy = (y + .5f) / H - .5f; c = c * (1 - .34f * cl(powf((dx * dx * 1.5f + dy * dy * 1.7f) * 1.25f, 1.25f))); auto sh = [](F v) { return v < .8f ? v : .8f + .2f * (1 - expf(-(v - .8f) / .2f)); }; c = {sh(c.r), sh(c.g), sh(c.b)}; F g = (rnd(x, y, f) + rnd(x, y, f + 5000) - 1) * .5f + (rnd(x / 2, y / 2, f + 900) - .5f) * .5f; F l = sqrtf(cl(lum(c))); c = c + V{1, 1, 1} * (g * .020f * (.25f + l)); FB[y * W + x] = c; } });
}
// ---------- overlays (captions, labels, end card), prepared by tools/overlay.py
struct Ov { int w, h, x, y; F a, b, fi, fo, dy; vector<uint8_t> d; };
static vector<Ov> OV;
static void loadOv(const string& dir) { std::ifstream in(dir + "/list.txt"); string ln; while (std::getline(in, ln)) { std::stringstream s(ln); Ov o; string fn; s >> fn >> o.w >> o.h >> o.x >> o.y >> o.a >> o.b >> o.fi >> o.fo >> o.dy; o.d.resize((size_t)o.w * o.h * 4); FILE* f = fopen((dir + "/" + fn).c_str(), "rb"); if (!f || fread(o.d.data(), 1, o.d.size(), f) != o.d.size()) { fprintf(stderr, "bad overlay %s\n", fn.c_str()); exit(1); } fclose(f); OV.push_back(std::move(o)); } }
static void compose(vector<uint8_t>& O, F t) {
    par(H, [&](int y) { for (int x = 0; x < W; x++) { V c = FB[y * W + x]; F* p = &c.r; for (int k = 0; k < 3; k++) O[((size_t)y * W + x) * 3 + k] = ENC[(int)(cl(p[k]) * 4096)]; } });
    for (auto& o : OV) { if (t < o.a || t >= o.b) continue; F al = 1; if (o.fi > 0) al *= ss(0, o.fi, t - o.a + .017f); if (o.fo > 0) al *= 1 - ss(o.b - o.fo, o.b, t); int oy = o.y + (int)(o.dy * (1 - (o.fi > 0 ? ss(0, o.fi, t - o.a) : 1))); for (int j = 0; j < o.h; j++) { int y = oy + j; if (y < 0 || y >= H) continue; for (int i = 0; i < o.w; i++) { int x = o.x + i; if (x < 0 || x >= W) continue; const uint8_t* s = &o.d[((size_t)j * o.w + i) * 4]; if (!s[3]) continue; F a = s[3] / 255.f * al; uint8_t* d = &O[((size_t)y * W + x) * 3]; for (int k = 0; k < 3; k++) d[k] = (uint8_t)(d[k] + (s[k] - d[k]) * a + .5f); } } }
}
static int BAD = 0;
int main(int ac, char** av) {
    if (ac < 3) { fprintf(stderr, "usage: render <root> <video#> [first last [step]]\n"); return 1; }
    ROOT = av[1]; int vid = atoi(av[2]); for (int i = 0; i < 256; i++) { F x = i / 255.f; LIN[i] = x <= .04045f ? x / 12.92f : powf((x + .055f) / 1.055f, 2.4f); } for (int i = 0; i <= 4096; i++) ENC[i] = (uint8_t)(enc1(i / 4096.f) * 255 + .5f);
    NT_ = std::max(1u, std::thread::hardware_concurrency()); initNoise(); string dir = ROOT + "/build/v" + av[2]; vector<Shot> S_; { std::ifstream in(dir + "/shots.txt"); string id; int a, n; while (in >> id >> a >> n) S_.push_back({id, a, n, n / 30.f}); } loadOv(dir + "/ov"); int tot = S_.back().start + S_.back().n; int f0 = ac > 3 ? atoi(av[3]) : 0, f1 = ac > 4 ? std::min(tot, atoi(av[4])) : tot, step = ac > 5 ? atoi(av[5]) : 1; vector<uint8_t> O((size_t)W * H * 3);
    for (int f = f0; f < f1; f += step) {
        size_t si = 0; while (si + 1 < S_.size() && f >= S_[si + 1].start) si++; const Shot& s = S_[si]; F t = (f - s.start) / 30.f, T = s.T; const string& k = s.id; F ex = 1;
        if (vid == 1) { if (k == "desert") s_desert(t, T); else if (k == "wall") s_wall(t, T), ex = 1.15f; else if (k == "xray") s_xray(t, T); else if (k == "slab") s_slab(t, T); else if (k == "ac") s_ac(t, T), ex = 1.1f; else if (k == "cooler") s_cooler(t, T); else if (k == "monsoon") s_monsoon(t, T); else if (k == "split") s_split(t, T); else if (k == "paper") s_paper(t, T, .36f, .45f, 1.15f, 1.5f); else if (k == "hall") s_hall(t, T); else if (k == "dry") s_dry(t, T); else s_end(t, T, "house", "house_z", .54f); }
        else { if (k == "hook") s_hook(t, T, 0); else if (k == "cant") s_hook(t, T, S_[0].T); else if (k == "dive") s_dive(t, T); else if (k == "stachy") s_paper(t, T, .66f, .55f, 1.35f, 1.05f); else if (k == "three") s_three(t, T, false); else if (k == "merge") s_three(t, T, true); else if (k == "air") s_air(t, T); else if (k == "ask") s_ask(t, T); else if (k == "size") s_size(t, T); else if (k == "paint") s_paint(t, T); else s_end(t, T, "drying", "drying_z", .55f); }
        { long bad = 0; for (auto& c : FB) for (const F* p = &c.r; p < &c.r + 3; p++) { uint32_t b; memcpy(&b, p, 4); if ((b & 0x7f800000u) == 0x7f800000u) bad++; } if (bad) { fprintf(stderr, "INVALID %ld values in frame %d (%s)\n", bad, f, k.c_str()); BAD++; } }  // raw bits: isnan() is unreliable under -ffast-math
        finish(f, ex); compose(O, f / 30.f); fwrite(O.data(), 1, O.size(), stdout); if (f % 60 == 0) fprintf(stderr, "%d/%d %s\n", f, tot, k.c_str());
    }
    return BAD ? 2 : 0;
}
