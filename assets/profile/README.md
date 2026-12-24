# Profile artwork

The little figure is habit’s original drawing. Its traced outline, size and
position are the same in both headers. The artwork sits on a transparent
canvas. Dark ink on light is the fallback when theme selection is unavailable.

The lowercase `habit` signature is an original continuous pen path with
rounded ends. The handwritten “hello” from Apple inspired the flowing motion.
The SVGs include no Apple artwork, fonts or other external assets.

The figure stays still. The signature slows at the turns, sweeps across the
`t` and ends with a separate dot over the `i`. The sequence runs once in
about 2.7 seconds. Only browsers that support CSS animation and report
`prefers-reduced-motion: no-preference` animate the path. Otherwise the
complete signature is visible from the start.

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
