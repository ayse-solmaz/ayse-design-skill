// ayse-design teması ve temel widget'lar. ayse_tokens.dart ile aynı klasöre koy.
import 'dart:math';
import 'dart:ui';

import 'package:flutter/material.dart';

import 'ayse_tokens.dart';

extension AyseContext on BuildContext {
  AyseColors get ayse => Theme.of(this).extension<AyseColors>()!;
}

ThemeData ayseTheme(Brightness b) {
  final c = b == Brightness.dark ? AyseColors.dark : AyseColors.light;
  final shape = RoundedRectangleBorder(
    borderRadius: BorderRadius.circular(AyseRadius.control),
  );
  OutlineInputBorder border(Color color, [double width = 1]) =>
      OutlineInputBorder(
        borderRadius: BorderRadius.circular(AyseRadius.control),
        borderSide: BorderSide(color: color, width: width),
      );
  return ThemeData(
    useMaterial3: true,
    brightness: b,
    scaffoldBackgroundColor: c.canvas,
    extensions: [c],
    colorScheme: ColorScheme.fromSeed(seedColor: c.action, brightness: b)
        .copyWith(
          primary: c.action,
          onPrimary: c.onAction,
          surface: c.solid,
          onSurface: c.text,
          error: c.danger,
        ),
    textTheme: TextTheme(
      displaySmall: AyseType.display.copyWith(color: c.text),
      headlineMedium: AyseType.title.copyWith(color: c.text),
      titleLarge: AyseType.section.copyWith(color: c.text),
      titleMedium: AyseType.card.copyWith(color: c.text),
      bodyLarge: AyseType.body.copyWith(color: c.text),
      bodyMedium: AyseType.body.copyWith(color: c.text2),
      bodySmall: AyseType.small.copyWith(color: c.text2),
      labelLarge: AyseType.button,
      labelSmall: AyseType.label.copyWith(color: c.text3),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        minimumSize: const Size(48, 48),
        shape: shape,
        textStyle: AyseType.button,
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        minimumSize: const Size(48, 48),
        shape: shape,
        textStyle: AyseType.button,
        foregroundColor: c.actionText,
        backgroundColor: c.glassStrong,
        side: BorderSide(color: c.actionText),
      ),
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: c.glassStrong,
      hintStyle: AyseType.body.copyWith(color: c.text3),
      enabledBorder: border(c.fieldLine),
      focusedBorder: border(c.actionText, 2),
      errorBorder: border(c.danger),
      focusedErrorBorder: border(c.danger, 2),
    ),
  );
}

/// Işık küreli zemin. Her ekranın en dışında bir kez kullanılır.
class AyseBackground extends StatelessWidget {
  const AyseBackground({super.key, required this.child});
  final Widget child;

  @override
  Widget build(BuildContext context) {
    final c = context.ayse;
    Widget orb(double size, Color color) => ImageFiltered(
      imageFilter: ImageFilter.blur(
        sigmaX: AyseBlur.orb,
        sigmaY: AyseBlur.orb,
        tileMode: TileMode.decal,
      ),
      child: Container(
        width: size,
        height: size,
        decoration: BoxDecoration(color: color, shape: BoxShape.circle),
      ),
    );
    return ColoredBox(
      color: c.canvas,
      child: Stack(
        fit: StackFit.expand,
        children: [
          Positioned(left: -80, top: -90, child: orb(340, c.orb1)),
          Positioned(right: -90, bottom: 60, child: orb(300, c.orb2)),
          Positioned(left: 120, top: 300, child: orb(230, c.orb3)),
          const IgnorePointer(
            child: RepaintBoundary(child: CustomPaint(painter: _GrainPainter())),
          ),
          child,
        ],
      ),
    );
  }
}

/// Kumlu doku: flu zeminin dijital durmasını önler. Bir kez çizilir.
class _GrainPainter extends CustomPainter {
  const _GrainPainter();

  @override
  void paint(Canvas canvas, Size size) {
    final random = Random(3);
    final points = List.generate(
      min(size.width * size.height ~/ 14, 40000),
      (_) => Offset(
        random.nextDouble() * size.width,
        random.nextDouble() * size.height,
      ),
    );
    canvas.drawPoints(
      PointMode.points,
      points,
      Paint()
        ..color = const Color(0x14FFFFFF)
        ..strokeWidth = 1,
    );
  }

  @override
  bool shouldRepaint(_GrainPainter oldDelegate) => false;
}

/// Buzlu cam yüzey: kart, gezinme çubuğu, seçim kutusu.
class Glass extends StatelessWidget {
  const Glass({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(AyseSpace.s4),
    this.radius = AyseRadius.card,
    this.onTap,
  });
  final Widget child;
  final EdgeInsetsGeometry padding;
  final double radius;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final c = context.ayse;
    final r = BorderRadius.circular(radius);
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: r,
        boxShadow: AyseShadow.glass(Theme.of(context).brightness),
      ),
      child: ClipRRect(
        borderRadius: r,
        child: BackdropFilter(
          filter: ImageFilter.blur(
            sigmaX: AyseBlur.glass,
            sigmaY: AyseBlur.glass,
          ),
          child: Material(
            color: c.glass,
            shape: RoundedRectangleBorder(
              borderRadius: r,
              side: BorderSide(color: c.edge),
            ),
            child: InkWell(
              onTap: onTap,
              borderRadius: r,
              child: Padding(padding: padding, child: child),
            ),
          ),
        ),
      ),
    );
  }
}

/// Küçük etiket. Bütün arayüz metinlerini elle küçük harfle yaz: toLowerCase() Türkçe I harfini bozar.
class AyseLabel extends StatelessWidget {
  const AyseLabel(this.text, {super.key});
  final String text;

  @override
  Widget build(BuildContext context) =>
      Text(text, style: Theme.of(context).textTheme.labelSmall);
}
