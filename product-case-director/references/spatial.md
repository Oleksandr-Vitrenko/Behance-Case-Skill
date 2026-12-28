# Spatial art and mockups

## Choose the medium

Use real-world photography for context, illustration for a voice, volume for a meaningful silhouette and flat graphics for precise comparison. A tactile project might need fiber, clay, pressed paper or soft rubber. An austere app may need one folded translucent sheet. Avoid using silver as a universal synonym for premium.

## Blender workflow

- Start from a documented form. A stacked graph can suggest an undulating object, a book system can suggest a fanned page edge, a routing tool can suggest a bent rail. Write down what makes this form belong to the app. Avoid confusing an expressive object with an actual chart.
- Work in a new scene. Separate geometry, cameras and lights. Give meshes useful names. Use a curve with bevel, repeated profiles or a carefully subdivided surface. Inspect silhouettes in clay before materials. Check self-intersections at tight bends.
- Example for a layered form. Sample a normalized parameter u across a spline. Vary cross-section, roll and spacing with smooth functions. Keep the bevel smaller than half the thinnest dimension. Apply scale before beveling and check normals. Use a single aligned material change where the form turns. The number of ribs is a rendering choice, never a business metric.
- Test one broad rectangular key, a narrow strip to describe the edge, a dark reflecting surface to separate planes, and restrained fill. Rotate lights while watching highlights on curves. Separate roughness values by material. Keep highlights colored and shadows readable at final scale.
- Start with a low-sample silhouette test around 400 px. Try a complete three-quarter view, compressed profile, macro detail and opposing angle. Compare on the final background with real text. Track intentional crops. Allow extra transparent margin before positioning.
- Render at the actual placed pixel dimensions with alpha when compositing. Inspect denoising on small edges, moiré, thin reflections, transparency fringes and accidental intersections. Adjust sampling and geometry from the rendered result. Preserve the UI in its original color space outside the 3D view transform.
- Save the editable scene with relative paths. For multiple cameras, name and bind markers and verify each camera after reopening. Keep numbered transparent PNGs separate from upload-ready blocks. Share only clean assets authorized for redistribution.

## Mockup workflow

Check the license, resolution, device and visible aperture before choosing a scene. Prefer the original smart object. Otherwise identify the four display corners in clockwise order, preserve the UI aspect within the screen plane, and apply a single projective transform. Use a neutral matte if the proportions differ. Inspect the mask at every corner and center. No stretching, generated controls, duplicate logos or highlights over key labels. If the scene requires a misleading crop, change the scene. Pair strong perspective with a clean straight-on product view.

For motion requests, storyboard the interaction, identify start and end frames, animate a physically plausible camera or geometry and inspect intermediate frames. Supply a still fallback. Keep UI readable during the hold. Avoid inventing functionality through motion.
