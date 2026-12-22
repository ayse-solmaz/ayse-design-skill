"""tokens.json'dan her teknoloji için tema dosyası üretir ve kontrastı denetler.
Kullanım: python scripts/build_tokens.py [--check]   (--check: yalnız kontrast)"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
C = T["color"]
NOTE = "tokens.json'dan üretildi. Elle değiştirme: tokens.json'u düzenle, build_tokens.py çalıştır."


def rgba(v):
    if v.startswith("#"):
        return tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) + (1.0,)
    r, g, b, a = re.findall(r"[\d.]+", v)
    return int(r), int(g), int(b), float(a)


def over(top, base):
    r, g, b, a = rgba(top) if isinstance(top, str) else top
    return tuple(x * a + y * (1 - a) for x, y in zip((r, g, b), base)) + (1.0,)


def lum(c):
    v = [x / 255 for x in c[:3]]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)


def check():
    bad = 0
    for m in ("light", "dark"):
        c = {k: v[m] for k, v in C.items()}
        canvas = rgba(c["canvas"])
        grounds = {"zemin": canvas, "cam": over(c["glass"], canvas), "düz": rgba(c["solid"])}
        for i in "123":  # camın arkasına küre denk geldiğinde
            grounds[f"cam+küre{i}"] = over(c["glass"], over(c[f"orb-{i}"], canvas))
        tests = [(f, n, g, 4.5) for f in ("text", "text-2", "text-3", "action-text", "danger", "warn", "ok")
                 for n, g in grounds.items()]
        tests += [("field-line", "cam", grounds["cam"], 3), ("action", "cam", grounds["cam"], 3)]
        tests += [("on-action", b, rgba(c[b]), 4.5) for b in ("action", "action-hover")]
        tests += [(f, f"{f}-soft/cam", over(c[f"{f}-soft"], grounds["cam"]), 4.5) for f in ("danger", "warn", "ok")]
        tests += [("action-text", "action-soft/cam", over(c["action-soft"], grounds["cam"]), 4.5)]
        tests += [(f, f"çıplak küre{i}", over(c[f"orb-{i}"], canvas), 4.5) for f in ("text", "text-2", "text-3") for i in "123"]
        for f, n, g, need in tests:
            r = ratio(over(c[f], g), g)
            if r < need:
                bad += 1
                print(f"KALDI {m:5} {f} / {n}: {r:.2f} (en az {need})")
    print("Kontrast: " + ("tamam" if not bad else f"{bad} sorun"))
    return bad


def camel(s):
    h, *t = s.split("-")
    return h + "".join(x[:1].upper() + x[1:] for x in t)


def write(rel, text):
    p = ROOT / "assets" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    print("yazıldı", rel)


def css():
    def mode(m):
        o = [f"  --{k}: {v[m]};" for k, v in C.items()]
        return o + [f"  --shadow-{k}: 0 {s['y']}px {s['blur']}px {s[m]};" for k, s in T["shadow"].items()]
    fx = [f"  --space-{k}: {v}px;" for k, v in T["space"].items()]
    fx += [f"  --radius-{k}: {v}px;" for k, v in T["radius"].items()]
    fx += [f"  --blur-{k}: {v}px;" for k, v in T["blur"].items()]
    fx += [f'  --font-sans: "{T["font"]["sans"]}", system-ui, sans-serif;']
    for k, t in T["type"].items():
        fx += [f"  --type-{k}: {t['weight']} {t['size'] / 16:g}rem/{t['line'] / t['size']:.3f} var(--font-{t['font']});",
               f"  --track-{k}: {t['tracking']}px;"]
    mo = T["motion"]
    fx += [f"  --t-{k}: {mo[k]}ms;" for k in ("fast", "base", "slow")]
    fx += [f"  --ease: cubic-bezier({', '.join(map(str, mo['ease']))});"]
    j = "\n".join
    write("web/tokens.css", f"/* {NOTE}\n   Varsayılan lacivert mod. Açık mod: <html data-theme=\"light\"> */\n"
          f":root, [data-theme=\"dark\"] {{\n  color-scheme: dark;\n{j(fx + mode('dark'))}\n}}\n\n"
          f"[data-theme=\"light\"] {{\n  color-scheme: light;\n{j(mode('light'))}\n}}\n")
    tw = [f"  --color-{k}: var(--{k});" for k in C]
    # değişken adları tokens.css ile aynı olduğundan burada yalnız değer verilir
    tw += [f"  --radius-{k}: {v}px;" for k, v in T["radius"].items()]
    tw += [f"  --font-sans: \"{T['font']['sans']}\", system-ui, sans-serif;"]
    for k, t in T["type"].items():
        tw += [f"  --text-{k}: {t['size'] / 16:g}rem;", f"  --text-{k}--line-height: {t['line'] / t['size']:.3f};",
               f"  --text-{k}--font-weight: {t['weight']};", f"  --text-{k}--letter-spacing: {t['tracking']}px;"]
    write("web/tailwind-theme.css", f"/* {NOTE}\n   Tailwind v4. Sıra: tailwindcss, tokens.css, bu dosya, components.css */\n@theme inline {{\n{j(tw)}\n}}\n")


def hexa(v):
    r, g, b, a = rgba(v)
    return f"0x{round(a * 255):02X}{r:02X}{g:02X}{b:02X}"


def dart():
    names = [camel(k) for k in C]
    o = [f"// {NOTE}", "import 'package:flutter/material.dart';", "",
         "class AyseColors extends ThemeExtension<AyseColors> {", "  const AyseColors({"]
    o += [f"    required this.{n}," for n in names] + ["  });", ""] + [f"  final Color {n};" for n in names]
    for m in ("light", "dark"):
        o += ["", f"  static const {m} = AyseColors("] + [f"    {camel(k)}: Color({hexa(v[m])})," for k, v in C.items()] + ["  );"]
    o += ["", "  @override", "  AyseColors copyWith() => this;", "", "  @override",
          "  AyseColors lerp(AyseColors? other, double t) {", "    if (other == null) return this;", "    return AyseColors("]
    o += [f"      {n}: Color.lerp({n}, other.{n}, t)!," for n in names] + ["    );", "  }", "}", ""]
    for cls, key in (("AyseSpace", "space"), ("AyseRadius", "radius"), ("AyseBlur", "blur")):
        o += [f"abstract final class {cls} {{"]
        o += [f"  static const double {'s' + k if key == 'space' else k} = {v};" for k, v in T[key].items()] + ["}", ""]
    o += ["abstract final class AyseMotion {"]
    o += [f"  static const {k} = Duration(milliseconds: {T['motion'][k]});" for k in ("fast", "base", "slow")]
    o += [f"  static const ease = Cubic({', '.join(map(str, T['motion']['ease']))});", "}", "", "abstract final class AyseType {"]
    for k, t in T["type"].items():
        o += [f"  static const {k} = TextStyle(", f"    fontFamily: '{T['font'][t['font']]}',", f"    fontSize: {t['size']},",
              f"    height: {t['line']} / {t['size']},", f"    fontWeight: FontWeight.w{t['weight']},",
              f"    letterSpacing: {t['tracking']},", "  );"]
    o += ["}", "", "abstract final class AyseShadow {"]
    for k, s in T["shadow"].items():
        o += [f"  static List<BoxShadow> {k}(Brightness b) => [", "    BoxShadow(",
              f"      color: Color(b == Brightness.dark ? {hexa(s['dark'])} : {hexa(s['light'])}),",
              f"      offset: const Offset(0, {s['y']}),", f"      blurRadius: {s['blur']},", "    ),", "  ];"]
    write("flutter/ayse_tokens.dart", "\n".join(o + ["}", ""]))


def ts():
    data = {"color": {m: {camel(k): v[m] for k, v in C.items()} for m in ("light", "dark")},
            "space": T["space"], "radius": T["radius"], "blur": T["blur"], "motion": T["motion"], "shadow": T["shadow"],
            "type": {k: {"fontFamily": f"{T['font'][t['font']].replace(' ', '')}_{t['weight']}"
                         + {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold"}[t["weight"]],
                         "fontSize": t["size"], "lineHeight": t["line"], "letterSpacing": t["tracking"]}
                     for k, t in T["type"].items()}}
    write("react-native/tokens.ts", f"// {NOTE}\nexport const tokens = {json.dumps(data, indent=2, ensure_ascii=False)} as const;\n\n"
          "export type Mode = keyof typeof tokens.color;\nexport type Palette = (typeof tokens.color)[Mode];\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    failed = check()
    if failed:
        sys.exit(1)
    if "--check" not in sys.argv:
        css(), dart(), ts()
