# Profile artwork

The little figure is a new line drawing based on habit’s original sketch.
It keeps the tilted head, curls and oversized nose. Both headers use the
same paths on a transparent canvas. Dark ink is the fallback when theme
selection is unavailable.

The lowercase `habit` signature is an original continuous pen path with
rounded ends. The handwritten “hello” from Apple inspired the flowing motion.
The SVGs include no Apple artwork, fonts or other external assets.

The pen and figure start together at 0.12 seconds. The figure crouches,
swings its arms, kicks left then right in midair and lands softly. Its
curls settle as the pen finishes the `t`. The last mark is the dot over
the `i`. Nothing loops.

The figure follows one arc above a stationary shadow. The arms and legs
have separate paths. Keep the same sequence of path commands across poses
so browsers can interpolate them. Browsers without CSS path animation
rotate the limbs instead. Reduced motion or no CSS animation support
shows the finished header immediately.

## Checking the header

1. Open [English](../../README.md) and [简体中文](../../README.zh-CN.md)
   at desktop width and 375 px. Switch between light and dark mode.
   The figure and the entire word should fit without horizontal scrolling.
2. With motion enabled, reload and watch the jump during the pen stroke.
   Both feet should clear the shadow as they alternate. Check that the legs
   stay attached, the head and toes stay in frame, and the figure returns
   to its starting pose without repeating.
3. Enable reduced motion before reloading. Both themes should immediately
   show the resting figure and the full signature, including the dot.
4. Remove the two `<source>` elements in a local preview. The remaining
   `<img>` should display the light version and have a translated alternative.
