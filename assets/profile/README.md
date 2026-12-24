# Profile artwork

The little figure is habit’s original drawing. Its traced outline, size and
position are the same in both headers. The artwork sits on a transparent
canvas. Dark ink on light is the fallback when theme selection is unavailable.

The lowercase `habit` signature is an original continuous pen path with
rounded ends. The handwritten “hello” from Apple inspired the flowing motion.
The SVGs include no Apple artwork, fonts or other external assets.

The pen and figure start together at 0.12 seconds. The figure crouches,
jumps with both feet off the ground, kicks left then right in midair and
lands softly. It settles into the original pose after two seconds while
the pen finishes the `t` and dots the `i`. Nothing loops.

The canvas extends above the drawing to leave room for the jump. A small
shadow stays on the ground and fades away as the figure settles.
The original drawing stays intact. During the jump, a CSS clip hides its
legs and two paths traced from the same outline pivot at the hips. The clip
and moving legs share the same timing. If the drawing changes, check their
alignment. Browsers without the required clip support keep the figure still.
Reduced motion or no CSS animation support shows the finished header immediately.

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
