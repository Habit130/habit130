# Profile artwork

`habit-header-light.svg` and `habit-header-dark.svg` share the same geometry
and differ only in color. Both have a transparent background; the light
version is the fallback when theme-aware picture sources are unsupported.

- The companion figure is habit's own drawing, with its traced outline smoothed.
- The `habit` lettering is original: one continuous round-capped stroke drawn
  from custom vector paths, not a font or outlined glyphs. The ring over the
  `i` is the only separate mark. Apple's handwritten “hello” inspired the
  flowing single-stroke direction only; no Apple artwork, font, or
  third-party asset was copied.
- The lettering writes itself on once using embedded CSS. Each file is
  self-contained: no script, SMIL, fonts, or external resources. With reduced
  motion, or where CSS animation is unsupported, the finished lettering is
  shown immediately.

## Checking the header

1. Open [English](../../README.md) and [简体中文](../../README.zh-CN.md)
   at desktop width and 375 px. Switch between light and dark mode.
   The figure and the entire word should fit without horizontal scrolling.
2. With motion enabled, reload and watch the stroke finish and the dot appear.
   Leave the page open to check that the animation does not repeat.
3. Enable reduced motion before reloading. The full word and dot should be
   visible immediately in both themes.
4. Remove the two `<source>` elements in a local preview. The remaining
   `<img>` should display the light version and have a translated alternative.
