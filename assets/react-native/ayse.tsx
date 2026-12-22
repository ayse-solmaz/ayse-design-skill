// ayse-design bileşenleri (Expo). tokens.ts ile aynı klasöre koy. Gerekli: expo-blur.
import { createContext, useContext, type ReactNode } from "react";
import { BlurView } from "expo-blur";
import { Platform, Pressable, StyleSheet, Text, View, type StyleProp, type TextProps, type ViewStyle } from "react-native";
import { tokens, type Mode, type Palette } from "./tokens";

/** Varsayılan lacivert mod. Açık mod için: <AyseMode.Provider value="light"> */
export const AyseMode = createContext<Mode>("dark");

export function useAyse() {
  const mode = useContext(AyseMode);
  return { mode, c: tokens.color[mode] as Palette, ...tokens } as const;
}

const soft = Platform.select({ web: { filter: `blur(${tokens.blur.orb}px)` } as ViewStyle, default: { opacity: 0.72 } });

export function AyseBackground({ children }: { children: ReactNode }) {
  const { c } = useAyse();
  const orb = (size: number, backgroundColor: string, pos: ViewStyle) => (
    <View style={[{ position: "absolute", width: size, height: size, borderRadius: size / 2, backgroundColor }, pos, soft]} />
  );
  return (
    <View style={{ flex: 1, overflow: "hidden", backgroundColor: c.canvas }}>
      <View pointerEvents="none" style={StyleSheet.absoluteFill}>
        {orb(340, c.orb1, { top: -90, left: -80 })}
        {orb(300, c.orb2, { bottom: 60, right: -90 })}
        {orb(230, c.orb3, { top: 300, left: 120 })}
      </View>
      {children}
    </View>
  );
}

export function Glass({ children, style }: { children: ReactNode; style?: StyleProp<ViewStyle> }) {
  const { c, mode } = useAyse();
  return (
    <BlurView
      intensity={tokens.blur.glass * 2}
      tint={mode}
      style={[{ backgroundColor: c.glass, borderColor: c.edge, borderWidth: 1, borderRadius: tokens.radius.card, padding: tokens.space[4], overflow: "hidden" }, style]}
    >
      {children}
    </BlurView>
  );
}

type TextKind = keyof typeof tokens.type;
/** Metinleri elle küçük harfle yaz: otomatik çeviri Türkçe I harfini bozabilir. */
export function T({ kind = "body", style, ...props }: TextProps & { kind?: TextKind }) {
  const { c } = useAyse();
  const color = kind === "label" ? c.text3 : kind === "body" || kind === "small" ? c.text2 : c.text;
  return <Text {...props} style={[tokens.type[kind], { color }, style]} />;
}

type ButtonProps = { label: string; onPress: () => void; variant?: "primary" | "secondary" | "ghost" | "danger"; disabled?: boolean };
export function Button({ label, onPress, variant = "primary", disabled }: ButtonProps) {
  const { c } = useAyse();
  const color = { primary: c.onAction, secondary: c.actionText, ghost: c.actionText, danger: c.danger }[variant];
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityState={{ disabled: !!disabled }}
      disabled={disabled}
      onPress={onPress}
      style={({ pressed }) => ({
        minHeight: 48, alignItems: "center", justifyContent: "center", paddingHorizontal: tokens.space[5],
        borderRadius: tokens.radius.control, borderWidth: 1,
        borderColor: variant === "secondary" ? c.actionText : "transparent",
        backgroundColor: variant === "primary" ? c.action : variant === "secondary" ? c.glassStrong : "transparent",
        opacity: disabled ? 0.55 : pressed ? 0.88 : 1,
      })}
    >
      <Text style={[tokens.type.button, { color }]}>{label}</Text>
    </Pressable>
  );
}
