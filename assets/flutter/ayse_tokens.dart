// tokens.json'dan üretildi. Elle değiştirme: tokens.json'u düzenle, build_tokens.py çalıştır.
import 'package:flutter/material.dart';

class AyseColors extends ThemeExtension<AyseColors> {
  const AyseColors({
    required this.canvas,
    required this.orb1,
    required this.orb2,
    required this.orb3,
    required this.glass,
    required this.glassStrong,
    required this.solid,
    required this.edge,
    required this.text,
    required this.text2,
    required this.text3,
    required this.action,
    required this.actionHover,
    required this.onAction,
    required this.actionText,
    required this.actionSoft,
    required this.line,
    required this.fieldLine,
    required this.danger,
    required this.dangerSoft,
    required this.warn,
    required this.warnSoft,
    required this.ok,
    required this.okSoft,
    required this.scrim,
  });

  final Color canvas;
  final Color orb1;
  final Color orb2;
  final Color orb3;
  final Color glass;
  final Color glassStrong;
  final Color solid;
  final Color edge;
  final Color text;
  final Color text2;
  final Color text3;
  final Color action;
  final Color actionHover;
  final Color onAction;
  final Color actionText;
  final Color actionSoft;
  final Color line;
  final Color fieldLine;
  final Color danger;
  final Color dangerSoft;
  final Color warn;
  final Color warnSoft;
  final Color ok;
  final Color okSoft;
  final Color scrim;

  static const light = AyseColors(
    canvas: Color(0xFFE9E9F6),
    orb1: Color(0x4C000080),
    orb2: Color(0x3D000080),
    orb3: Color(0xF2FFFFFF),
    glass: Color(0x75FFFFFF),
    glassStrong: Color(0xBFFFFFFF),
    solid: Color(0xFFFFFFFF),
    edge: Color(0x24000080),
    text: Color(0xFF000080),
    text2: Color(0xD6000080),
    text3: Color(0xC2000080),
    action: Color(0xFF000080),
    actionHover: Color(0xFF00005A),
    onAction: Color(0xFFFFFFFF),
    actionText: Color(0xFF000080),
    actionSoft: Color(0x1A000080),
    line: Color(0x24000080),
    fieldLine: Color(0x8C000080),
    danger: Color(0xFFA02812),
    dangerSoft: Color(0x14C2381F),
    warn: Color(0xFF6E4F19),
    warnSoft: Color(0xB8FFF1C4),
    ok: Color(0xFF0A4F41),
    okSoft: Color(0x242EC4B6),
    scrim: Color(0x73000040),
  );

  static const dark = AyseColors(
    canvas: Color(0xFF000080),
    orb1: Color(0x806874F8),
    orb2: Color(0xEB000024),
    orb3: Color(0x5C606CF0),
    glass: Color(0x17FFFFFF),
    glassStrong: Color(0x21FFFFFF),
    solid: Color(0xFF000060),
    edge: Color(0x2EFFFFFF),
    text: Color(0xFFFFFFFF),
    text2: Color(0xE0FFFFFF),
    text3: Color(0xCCFFFFFF),
    action: Color(0xFFFFFFFF),
    actionHover: Color(0xFFDFE2F7),
    onAction: Color(0xFF000080),
    actionText: Color(0xFFFFFFFF),
    actionSoft: Color(0x26FFFFFF),
    line: Color(0x29FFFFFF),
    fieldLine: Color(0x8CFFFFFF),
    danger: Color(0xFFFFD3D6),
    dangerSoft: Color(0x24FF8A80),
    warn: Color(0xFFFFE29A),
    warnSoft: Color(0x24E9C46A),
    ok: Color(0xFFB4F2DC),
    okSoft: Color(0x292EC4B6),
    scrim: Color(0xB2000028),
  );

  @override
  AyseColors copyWith() => this;

  @override
  AyseColors lerp(AyseColors? other, double t) {
    if (other == null) return this;
    return AyseColors(
      canvas: Color.lerp(canvas, other.canvas, t)!,
      orb1: Color.lerp(orb1, other.orb1, t)!,
      orb2: Color.lerp(orb2, other.orb2, t)!,
      orb3: Color.lerp(orb3, other.orb3, t)!,
      glass: Color.lerp(glass, other.glass, t)!,
      glassStrong: Color.lerp(glassStrong, other.glassStrong, t)!,
      solid: Color.lerp(solid, other.solid, t)!,
      edge: Color.lerp(edge, other.edge, t)!,
      text: Color.lerp(text, other.text, t)!,
      text2: Color.lerp(text2, other.text2, t)!,
      text3: Color.lerp(text3, other.text3, t)!,
      action: Color.lerp(action, other.action, t)!,
      actionHover: Color.lerp(actionHover, other.actionHover, t)!,
      onAction: Color.lerp(onAction, other.onAction, t)!,
      actionText: Color.lerp(actionText, other.actionText, t)!,
      actionSoft: Color.lerp(actionSoft, other.actionSoft, t)!,
      line: Color.lerp(line, other.line, t)!,
      fieldLine: Color.lerp(fieldLine, other.fieldLine, t)!,
      danger: Color.lerp(danger, other.danger, t)!,
      dangerSoft: Color.lerp(dangerSoft, other.dangerSoft, t)!,
      warn: Color.lerp(warn, other.warn, t)!,
      warnSoft: Color.lerp(warnSoft, other.warnSoft, t)!,
      ok: Color.lerp(ok, other.ok, t)!,
      okSoft: Color.lerp(okSoft, other.okSoft, t)!,
      scrim: Color.lerp(scrim, other.scrim, t)!,
    );
  }
}

abstract final class AyseSpace {
  static const double s1 = 4;
  static const double s2 = 8;
  static const double s3 = 12;
  static const double s4 = 16;
  static const double s5 = 24;
  static const double s6 = 32;
  static const double s7 = 48;
  static const double s8 = 64;
}

abstract final class AyseRadius {
  static const double sm = 8;
  static const double md = 12;
  static const double control = 12;
  static const double card = 20;
  static const double nav = 24;
  static const double sheet = 28;
  static const double pill = 999;
}

abstract final class AyseBlur {
  static const double glass = 20;
  static const double nav = 28;
  static const double orb = 64;
}

abstract final class AyseMotion {
  static const fast = Duration(milliseconds: 150);
  static const base = Duration(milliseconds: 300);
  static const slow = Duration(milliseconds: 600);
  static const ease = Cubic(0.2, 0.7, 0.2, 1);
}

abstract final class AyseType {
  static const display = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 42,
    height: 48 / 42,
    fontWeight: FontWeight.w700,
    letterSpacing: -1.4,
  );
  static const title = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 30,
    height: 38 / 30,
    fontWeight: FontWeight.w700,
    letterSpacing: -0.9,
  );
  static const section = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 21,
    height: 28 / 21,
    fontWeight: FontWeight.w700,
    letterSpacing: -0.4,
  );
  static const card = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 17,
    height: 24 / 17,
    fontWeight: FontWeight.w700,
    letterSpacing: -0.2,
  );
  static const body = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 15,
    height: 24 / 15,
    fontWeight: FontWeight.w500,
    letterSpacing: 0,
  );
  static const small = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 13,
    height: 20 / 13,
    fontWeight: FontWeight.w500,
    letterSpacing: 0,
  );
  static const button = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 15,
    height: 20 / 15,
    fontWeight: FontWeight.w700,
    letterSpacing: 0,
  );
  static const label = TextStyle(
    fontFamily: 'Poppins',
    fontSize: 12,
    height: 16 / 12,
    fontWeight: FontWeight.w600,
    letterSpacing: 0.2,
  );
}

abstract final class AyseShadow {
  static List<BoxShadow> glass(Brightness b) => [
    BoxShadow(
      color: Color(b == Brightness.dark ? 0x4C000028 : 0x1A000040),
      offset: const Offset(0, 8),
      blurRadius: 26,
    ),
  ];
  static List<BoxShadow> nav(Brightness b) => [
    BoxShadow(
      color: Color(b == Brightness.dark ? 0x73000028 : 0x2E000040),
      offset: const Offset(0, 10),
      blurRadius: 30,
    ),
  ];
  static List<BoxShadow> action(Brightness b) => [
    BoxShadow(
      color: Color(b == Brightness.dark ? 0x59000028 : 0x3D000080),
      offset: const Offset(0, 8),
      blurRadius: 20,
    ),
  ];
}
