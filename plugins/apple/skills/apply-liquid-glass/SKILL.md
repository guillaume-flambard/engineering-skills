---
name: apply-liquid-glass
description: "Apply or review Apple's Liquid Glass in a SwiftUI, UIKit or AppKit interface the way Apple's guidelines describe it: glass for the controls and navigation layer, never the content; regular by default, clear only over rich media; no glass layered on glass; system components first; concentric corners; and a check with Reduce Transparency, Reduce Motion and Increase Contrast. Use when adding glass or translucent surfaces, when an Apple interface \"looks glassy and off\", or when reviewing nested panels and corner radii."
license: MIT
---

# Apply Liquid Glass: a functional layer, not a decoration

Liquid Glass is Apple's material for the layer of controls and navigation that floats above content. Most mistakes come from treating it as a style to spread everywhere. This skill applies Apple's own rules, each with its source in the Human Interface Guidelines or the developer documentation (read on 2026-11-28).

## Inputs

- The screens and their structure: what is content, what is navigation or controls.
- The SDK the app builds with (`xcodebuild -version`): standard components adopt Liquid Glass when built with a recent SDK.

## Steps

1. **Sort the layers.** Mark each surface as content or as controls and navigation. Glass goes on the controls and navigation layer only; content uses standard materials. Apple: "Don't use Liquid Glass in the content layer." Transient controls such as a slider or a toggle may take on glass while being used. Done when every surface has its layer.
2. **System components first.** Bars, sheets, popovers and standard controls adopt Liquid Glass automatically when rebuilt with the latest SDK. Prefer them to custom recreations, and do not hard-code their sizes or positions. Add custom glass only where no system component does the job, and sparingly.
3. **Regular or clear.** Regular is the default, for components with text. Clear only for components over visually rich backgrounds such as photos or video; over bright content, add a dark dimming layer behind clear glass so the control stays legible (Apple suggests about 35% opacity).
4. **No glass on glass.** Do not stack or crowd glass elements on top of each other: no glass panel inside a glass card inside a glass sidebar.
5. **Concentric corners.** Nested rounded shapes follow their container: the inner radius is the outer radius minus the spacing between them. Use the system APIs: `ConcentricRectangle` in SwiftUI, `cornerConfiguration` with `.containerConcentric(minimum:)` in UIKit. Avoid one radius for everything.
6. **Motion with a purpose.** Animation explains a change, a place or a relationship; no permanent motion, no decorative parallax, nothing that slows interaction.
7. **Check the accessibility settings.** Reduce Transparency, Reduce Motion and Increase Contrast can remove or change glass effects. Run every custom glass surface with each setting on, in light and dark, and check that text and controls stay legible.
8. **App icons are layered.** The system applies lighting, refraction and shadow to the layers; build them in Icon Composer instead of baking the effect into a flat image.

Template: [assets/template.md](assets/template.md) for a glass review.

## Writing the document

- Name an Apple API, a version or a date only if you read it during this task, in the installed SDK or on Apple's site; otherwise write it as "to confirm in the installed SDK". Memory is not a source.
- Lead with the verdict and the changes, in a few lines; details after, only if they change a decision.
- Name each surface and the rule it follows or breaks.
- Quote Apple's wording when a rule is disputed, with the page.
- Short: one line per surface that passes.

## Mistakes, and what to do instead

- Glass on content (cards, lists, documents). Standard materials for content.
- Clear glass because it "looks more Apple". Regular by default.
- A glass pass applied to the whole app afterwards. Decide per layer.
- Rebuilding a system bar or control with custom glass. Use the system component.
- One corner radius everywhere. Concentric shapes.
- Testing only with default settings. Turn on Reduce Transparency, Reduce Motion and Increase Contrast.

## Ready for the next step when

- [ ] Every surface is marked content or controls and navigation; glass sits only on the latter.
- [ ] System components are used wherever one exists.
- [ ] Clear glass appears only over rich media, with a dimming layer over bright content.
- [ ] No glass element is layered on another.
- [ ] Nested shapes are concentric.
- [ ] Every custom glass surface was checked with Reduce Transparency, Reduce Motion and Increase Contrast, in light and dark.

## Worked example (illustration)

A photo-library app on the current SDK. The review found glass on the photo grid's cards (content: moved to standard material), a custom glass toolbar (replaced by the system toolbar, which adopts Liquid Glass on its own), and a clear-glass filter bar over white photos that became unreadable (dimming layer added). With Reduce Transparency on, the custom zoom control lost its contrast; its text colour was moved to a semantic colour.

## Sources

- Human Interface Guidelines, Materials: https://developer.apple.com/design/human-interface-guidelines/materials
- Adopting Liquid Glass: https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass
- `ConcentricRectangle`: https://developer.apple.com/documentation/swiftui/concentricrectangle
- Human Interface Guidelines, App icons: https://developer.apple.com/design/human-interface-guidelines/app-icons

## Next step

Verify the change with `verify-apple-change`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/apply-liquid-glass/](../../evals/apply-liquid-glass/).
