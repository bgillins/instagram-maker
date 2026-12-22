// Guide engine: turns stills into a moving storyboard. C++17, CPU only, no libraries.
// build: g++ -O3 -march=native -std=c++17 -o guide guide.cpp -lpthread     (no -ffast-math: it once produced NaN flashes)
// use:   guide <shots.txt> <width> <height> <firstFrame> <endFrame> > frames.rgb
// Each still is re-projected through its depth map (parallax), "before" blends to "after" along a reveal, then drips / rain.
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <thread>
#include <vector>
using std::string; using std::vector; typedef float F;
struct V { F r, g, b; };
static V operator+(V a, V b) { return {a.r + b.r, a.g + b.g, a.b + b.b}; }
static V operator*(V a, F s) { return {a.r * s, a.g * s, a.b * s}; }
static F cl(F x, F a = 0, F b = 1) { return x < a ? a : x > b ? b : x; }
static F ss(F a, F b, F x) { x = cl((x - a) / std::max(1e-6f, b - a)); return x * x * (3 - 2 * x); }
static F mix(F a, F b, F t) { return a + (b - a) * t; }
static V mix(V a, V b, F t) { return a * (1 - t) + b * t; }

struct Img { int w, h, c; vector<uint8_t> d; };
static Img* load(const string& p) {
    static std::map<string, Img*> C; if (p == "-") return nullptr; if (C.count(p)) return C[p];
    FILE* f = fopen(p.c_str(), "rb"); int hd[3]; if (!f || fread(hd, 4, 3, f) != 3) { fprintf(stderr, "cannot read %s\n", p.c_str()); exit(1); }
    Img* I = new Img{hd[0], hd[1], hd[2], {}}; I->d.resize((size_t)hd[0] * hd[1] * hd[2]);
    if (fread(I->d.data(), 1, I->d.size(), f) != I->d.size()) { fprintf(stderr, "short file %s\n", p.c_str()); exit(1); } fclose(f); return C[p] = I;
}
static F mono(const Img* I, F u, F v) {      // depth maps
    F x = cl(cl(u) * I->w - .5f, 0, I->w - 1.001f), y = cl(cl(v) * I->h - .5f, 0, I->h - 1.001f); int a = (int)x, b = (int)y; F fx = x - a, fy = y - b; const uint8_t *p = &I->d[(size_t)b * I->w + a], *q = p + I->w;
    return mix(mix(p[0], p[1], fx), mix(q[0], q[1], fx), fy) / 255;
}
static V px(const Img* I, F u, F v) {
    F x = cl(cl(u) * I->w - .5f, 0, I->w - 1.001f), y = cl(cl(v) * I->h - .5f, 0, I->h - 1.001f); int a = (int)x, b = (int)y; F fx = x - a, fy = y - b, A = (1 - fx) * (1 - fy) / 255, B = fx * (1 - fy) / 255, C = (1 - fx) * fy / 255, D = fx * fy / 255; const uint8_t *p = &I->d[((size_t)b * I->w + a) * 3], *q = p + (size_t)I->w * 3;
    return {p[0] * A + p[3] * B + q[0] * C + q[3] * D, p[1] * A + p[4] * B + q[1] * C + q[4] * D, p[2] * A + p[5] * B + q[2] * C + q[5] * D};
}
static uint32_t hs(uint32_t x) { x ^= x >> 16; x *= 0x7feb352du; x ^= x >> 15; x *= 0x846ca68bu; return x ^ (x >> 16); }
static F rnd(int a, int b = 0, int c = 0) { return (hs((uint32_t)a * 73856093u ^ hs((uint32_t)b * 19349663u ^ hs((uint32_t)c * 83492791u + 11u))) & 0xffffff) / 16777216.f; }
static F vn(F x, F y) { int a = (int)floorf(x), b = (int)floorf(y); F u = ss(0, 1, x - a), v = ss(0, 1, y - b); return mix(mix(rnd(a, b), rnd(a + 1, b), u), mix(rnd(a, b + 1), rnd(a + 1, b + 1), u), v); }
static F fbm(F x, F y) { return .5f * vn(x, y) + .27f * vn(x * 2.1f, y * 2.1f) + .15f * vn(x * 4.3f, y * 4.3f) + .08f * vn(x * 9, y * 9); }

struct Shot { int start, n; string a, b, z; F c0[3], c1[3]; string ease, reveal; F rx, ry, r0, r1; F rain, par; vector<F> drips, rings; };
struct Cam { F cx, cy, z, k; const Img* D;
    F q(F u, F v) const { return z * (1 + k * ((D ? mono(D, u, v) : .5f) - .5f)); }
    void inv(F X, F Y, F& u, F& v) const { u = cx; v = cy; for (int i = 0; i < (D ? 5 : 1); i++) { F s = q(u, v); u = cx + (X - .5f) / s; v = cy + (Y - .5f) / s; } }
    void fwd(F u, F v, F& X, F& Y) const { F s = q(u, v); X = .5f + (u - cx) * s; Y = .5f + (v - cy) * s; } };

int main(int c, char** a) {
    if (c < 6) { fprintf(stderr, "guide shots.txt W H first end\n"); return 1; }
    const int W = atoi(a[2]), H = atoi(a[3]), f0 = atoi(a[4]), f1 = atoi(a[5]); vector<Shot> S; std::ifstream in(a[1]); string l;
    while (std::getline(in, l)) { if (l.empty()) continue; std::istringstream s(l); Shot x; int nd; s >> x.start >> x.n >> x.a >> x.b >> x.z; for (F& q : x.c0) s >> q; for (F& q : x.c1) s >> q; s >> x.ease >> x.reveal >> x.rx >> x.ry >> x.r0 >> x.r1 >> x.rain >> x.par >> nd; x.drips.resize(nd * 3); for (F& q : x.drips) s >> q; s >> nd; x.rings.resize(nd * 3); for (F& q : x.rings) s >> q; if (!s) { fprintf(stderr, "bad shot line: %s\n", l.c_str()); return 1; } S.push_back(x); }
    static const F J4[4][2] = {{.125f, .375f}, {.625f, .125f}, {.375f, .875f}, {.875f, .625f}}, J2[2][2] = {{.25f, .25f}, {.75f, .75f}}; const int NJ = W >= 1080 ? 4 : 2; const F(*J)[2] = NJ == 4 ? J4 : J2;
    const int NT = std::max(1u, std::thread::hardware_concurrency()); vector<V> B(W * H); vector<uint8_t> O(W * H * 3);
    for (int f = f0; f < f1; f++) {
        const Shot* s = nullptr; for (auto& x : S) if (f >= x.start && f < x.start + x.n) s = &x; if (!s) { fprintf(stderr, "no shot at frame %d\n", f); return 1; }
        F t = (f - s->start) / 30.f, p = s->n > 1 ? (F)(f - s->start) / (s->n - 1) : 0, e = s->ease == "rush" ? p * p * p : s->ease == "linear" ? p : ss(0, 1, p) * .6f + p * .4f;
        Img *A = load(s->a), *A2 = load(s->b); Cam C; C.D = load(s->z); C.z = s->c0[2] * powf(s->c1[2] / s->c0[2], e); C.k = C.D ? s->par * (.2f + .8f * e) : 0; F m = .5f / (C.z * (1 - .5f * C.k));
        C.cx = mix(s->c0[0], s->c1[0], e) + .0016f * sinf(t * 1.3f); C.cy = mix(s->c0[1], s->c1[1], e) + .0012f * sinf(t * 1.7f + 2); C.cx = m < .5f ? cl(C.cx, m, 1 - m) : .5f; C.cy = m < .5f ? cl(C.cy, m, 1 - m) : .5f;   // never show past the photo edge
        F g = A2 ? ss(s->r0, s->r1, p) : 0; std::atomic<int> row{0}; std::atomic<bool> bad{false}; vector<std::thread> T;
        for (int k = 0; k < NT; k++) T.emplace_back([&] { for (int y; (y = row++) < H;) for (int x = 0; x < W; x++) {
            V o{0, 0, 0}; F cu, cv; C.inv((x + .5f) / W, (y + .5f) / H, cu, cv); const F iz = 1 / C.q(cu, cv); for (int ji = 0; ji < NJ; ji++) { const F* j = J[ji]; F u = cu + (j[0] - .5f) / W * iz, v = cv + (j[1] - .5f) / H * iz; V q = px(A, u, v);
                if (A2 && g > 0) { F w = g; if (s->reveal != "fade") { F n = 0, d; if (s->reveal == "radial") d = hypotf(u - s->rx, (v - s->ry) * (F)H / W) / 1.9f; else if (s->reveal == "right") d = u; else d = v; F lim = g * 1.35f - .02f - d; if (lim > -.2f && lim < .32f && s->reveal != "right") n = (fbm(u * 9, v * 16) - .5f) * .35f; w = ss(0, .12f, g * 1.35f - .02f - d - n * std::min(1.f, g * 4)); if (g >= 1) w = 1; } q = mix(q, px(A2, u, v), w); }
                o = o + q; } B[y * W + x] = o * (1.f / NJ); } });
        for (auto& x : T) x.join();
        auto dab = [&](F X, F Y, F X2, F Y2, F w, F al) { F dx = X2 - X, dy = Y2 - Y, L = dx * dx + dy * dy + 1e-6f; for (int y = std::max(0, (int)(std::min(Y, Y2) - w - 1)); y <= std::min(H - 1, (int)(std::max(Y, Y2) + w + 1)); y++) for (int x = std::max(0, (int)(std::min(X, X2) - w - 1)); x <= std::min(W - 1, (int)(std::max(X, X2) + w + 1)); x++) { F h = cl(((x - X) * dx + (y - Y) * dy) / L), d = hypotf(x - X - dx * h, y - Y - dy * h), k = al * cl(w - d + .5f); if (k > 0) B[y * W + x] = mix(B[y * W + x], V{.86f, .91f, .95f}, k); } };
        for (size_t i = 0; i + 2 < s->drips.size(); i += 3) for (int n = 0; n < 5; n++) { F q = t * 1.5f + n / 5.f + i * .13f, h = q - floorf(q), X, Y, X2, Y2; C.fwd(s->drips[i] + (rnd((int)q, n) - .5f) * .012f, s->drips[i + 1], X, Y); C.fwd(s->drips[i], s->drips[i + 2], X2, Y2); F yy = mix(Y, Y2, h * h) * H; dab(X * W, yy, X * W, yy + (.004f + .016f * h) * H, W / 640.f, .5f); }
        if (s->rain > 0) for (int i = 0; i < 420 * s->rain; i++) { F z = rnd(i, 3), sp = 1.6f + z, q = t * sp + rnd(i, 1), h = q - floorf(q), X = rnd(i, (int)q) * 1.1f, Y = h * 1.2f - .1f; dab(X * W, Y * H, (X - .012f) * W, (Y + .03f + .03f * z) * H, W / 1300.f * (1 + z), .13f + .2f * z); }
        // glowing "look here" rings that pop on, then pulse
        for (size_t i = 0; i + 2 < s->rings.size(); i += 3) { F age = t - s->rings[i + 2] * s->n / 30.f, X, Y; if (age <= 0) continue; C.fwd(s->rings[i], s->rings[i + 1], X, Y); X *= W; Y *= H;
            F on = ss(0, .22f, age), R = W * .062f * (on + .18f * sinf(on * 3.14159f)), ph = age / 1.25f - floorf(age / 1.25f), R2 = R * (1 + 1.1f * ph); V blue{.35f, .68f, 1.f};
            int m = (int)(R * 2.6f) + 2; for (int y = std::max(0, (int)Y - m); y <= std::min(H - 1, (int)Y + m); y++) for (int x = std::max(0, (int)X - m); x <= std::min(W - 1, (int)X + m); x++) { F d = hypotf(x - X, y - Y), w = W * .0035f;
                F k = .95f * expf(-powf((d - R) / w, 2)) + .4f * expf(-powf((d - R) / (w * 4), 2)) + (d < R ? .2f + .15f * d / R : 0) + .6f * (1 - ph) * expf(-powf((d - R2) / (w * .8f), 2)) + expf(-powf(d / (W * .007f), 2)); V& p = B[y * W + x]; k = cl(k * on); p = mix(p, mix(blue, V{1, 1, 1}, .35f * k), k); } }
        for (int i = 0; i < W * H; i++) { V v = B[i]; if (!std::isfinite(v.r + v.g + v.b)) bad = true; O[i * 3] = (uint8_t)(cl(v.r) * 255 + .5f); O[i * 3 + 1] = (uint8_t)(cl(v.g) * 255 + .5f); O[i * 3 + 2] = (uint8_t)(cl(v.b) * 255 + .5f); }
        if (bad) { fprintf(stderr, "INVALID pixels in frame %d\n", f); return 2; }
        if (fwrite(O.data(), 1, O.size(), stdout) != O.size()) return 1;
    }
}
