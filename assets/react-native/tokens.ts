// tokens.json'dan üretildi. Elle değiştirme: tokens.json'u düzenle, build_tokens.py çalıştır.
export const tokens = {
  "color": {
    "light": {
      "canvas": "#E9E9F6",
      "orb1": "rgba(0,0,128,0.30)",
      "orb2": "rgba(0,0,128,0.24)",
      "orb3": "rgba(255,255,255,0.95)",
      "glass": "rgba(255,255,255,0.46)",
      "glassStrong": "rgba(255,255,255,0.75)",
      "solid": "#FFFFFF",
      "edge": "rgba(0,0,128,0.14)",
      "text": "#000080",
      "text2": "rgba(0,0,128,0.84)",
      "text3": "rgba(0,0,128,0.76)",
      "action": "#000080",
      "actionHover": "#00005A",
      "onAction": "#FFFFFF",
      "actionText": "#000080",
      "actionSoft": "rgba(0,0,128,0.10)",
      "line": "rgba(0,0,128,0.14)",
      "fieldLine": "rgba(0,0,128,0.55)",
      "danger": "#A02812",
      "dangerSoft": "rgba(194,56,31,0.08)",
      "warn": "#6E4F19",
      "warnSoft": "rgba(255,241,196,0.72)",
      "ok": "#0A4F41",
      "okSoft": "rgba(46,196,182,0.14)",
      "scrim": "rgba(0,0,64,0.45)"
    },
    "dark": {
      "canvas": "#000080",
      "orb1": "rgba(104,116,248,0.50)",
      "orb2": "rgba(0,0,36,0.92)",
      "orb3": "rgba(96,108,240,0.36)",
      "glass": "rgba(255,255,255,0.09)",
      "glassStrong": "rgba(255,255,255,0.13)",
      "solid": "#000060",
      "edge": "rgba(255,255,255,0.18)",
      "text": "#FFFFFF",
      "text2": "rgba(255,255,255,0.88)",
      "text3": "rgba(255,255,255,0.80)",
      "action": "#FFFFFF",
      "actionHover": "#DFE2F7",
      "onAction": "#000080",
      "actionText": "#FFFFFF",
      "actionSoft": "rgba(255,255,255,0.15)",
      "line": "rgba(255,255,255,0.16)",
      "fieldLine": "rgba(255,255,255,0.55)",
      "danger": "#FFD3D6",
      "dangerSoft": "rgba(255,138,128,0.14)",
      "warn": "#FFE29A",
      "warnSoft": "rgba(233,196,106,0.14)",
      "ok": "#B4F2DC",
      "okSoft": "rgba(46,196,182,0.16)",
      "scrim": "rgba(0,0,40,0.70)"
    }
  },
  "space": {
    "1": 4,
    "2": 8,
    "3": 12,
    "4": 16,
    "5": 24,
    "6": 32,
    "7": 48,
    "8": 64
  },
  "radius": {
    "sm": 8,
    "md": 12,
    "control": 12,
    "card": 20,
    "nav": 24,
    "sheet": 28,
    "pill": 999
  },
  "blur": {
    "glass": 20,
    "nav": 28,
    "orb": 64
  },
  "motion": {
    "fast": 150,
    "base": 300,
    "slow": 600,
    "ease": [
      0.2,
      0.7,
      0.2,
      1
    ]
  },
  "shadow": {
    "glass": {
      "y": 8,
      "blur": 26,
      "light": "rgba(0,0,64,0.10)",
      "dark": "rgba(0,0,40,0.30)"
    },
    "nav": {
      "y": 10,
      "blur": 30,
      "light": "rgba(0,0,64,0.18)",
      "dark": "rgba(0,0,40,0.45)"
    },
    "action": {
      "y": 8,
      "blur": 20,
      "light": "rgba(0,0,128,0.24)",
      "dark": "rgba(0,0,40,0.35)"
    }
  },
  "type": {
    "display": {
      "fontFamily": "Poppins_700Bold",
      "fontSize": 42,
      "lineHeight": 48,
      "letterSpacing": -1.4
    },
    "title": {
      "fontFamily": "Poppins_700Bold",
      "fontSize": 30,
      "lineHeight": 38,
      "letterSpacing": -0.9
    },
    "section": {
      "fontFamily": "Poppins_700Bold",
      "fontSize": 21,
      "lineHeight": 28,
      "letterSpacing": -0.4
    },
    "card": {
      "fontFamily": "Poppins_700Bold",
      "fontSize": 17,
      "lineHeight": 24,
      "letterSpacing": -0.2
    },
    "body": {
      "fontFamily": "Poppins_500Medium",
      "fontSize": 15,
      "lineHeight": 24,
      "letterSpacing": 0
    },
    "small": {
      "fontFamily": "Poppins_500Medium",
      "fontSize": 13,
      "lineHeight": 20,
      "letterSpacing": 0
    },
    "button": {
      "fontFamily": "Poppins_700Bold",
      "fontSize": 15,
      "lineHeight": 20,
      "letterSpacing": 0
    },
    "label": {
      "fontFamily": "Poppins_600SemiBold",
      "fontSize": 12,
      "lineHeight": 16,
      "letterSpacing": 0.2
    }
  }
} as const;

export type Mode = keyof typeof tokens.color;
export type Palette = (typeof tokens.color)[Mode];
