# The lookout

A dog in a red scarf watches a sailboat from a wildflower-covered headland.
The light illustration shows sunrise. The dark one adds moonlight, a shooting
star and the beam from the lighthouse. Both versions use a 1600 × 510 viewBox
and scale to the width of the profile. The sunrise scene doubles as the fallback.

The coast and its characters are original vector artwork for this profile.
The lowercase `habit` signature retains the original continuous pen path and
the separate ring over the `i`. The earlier companion drawing by habit remains
in the repository history. No third-party images, fonts or scripts are used.

Only the signature animates. The stroke and dot finish once, in about
2.2 seconds. Animation is opt-in through the CSS motion preference.
With reduced motion or without CSS animation support, the final artwork
is the default.

## Checking the header

1. Open [English](../../README.md) and [简体中文](../../README.zh-CN.md)
   at desktop width and 375 px. Switch between light and dark mode.
   Check the entire shoreline, dog, signature and lighthouse for clipping.
2. Reload with motion enabled. The signature should finish with the dot
   and stay visible. The scenery should remain still.
3. Enable reduced motion before reloading. The full word and dot should be
   visible immediately in both themes.
4. Remove the two `<source>` elements in a local preview. The remaining
   `<img>` should display the sunrise scene and have a translated alternative.
