# Motion and performance

Motion should explain state and spatial relationships, not compensate for weak hierarchy. Keep it purposeful, consistent, interruptible, performant, and optional where it is not essential.

Performance is part of UX. Slow fonts, oversized images, layout shifts, blocked interactions, heavy client bundles, and unnecessary animations undermine perceived quality.

## Practical rules

- Optimize image format, dimensions, responsive sources, and loading priority.
- Reserve image/media dimensions to reduce layout shift.
- Subset and preload fonts only when justified; provide robust fallback stacks.
- Avoid unnecessary JavaScript and heavy dependencies for simple interactions.
- Prefer transforms/opacity for animation where appropriate.
- Measure real performance rather than assuming a small source file is fast.
- Use browser performance tools and Core Web Vitals as diagnostic signals, not the entire UX picture.
- Respect reduced-motion settings and avoid infinite animation that competes with reading.
