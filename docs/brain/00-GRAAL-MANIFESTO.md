# GRAAL Design Manifesto

GRAAL exists to improve the quality of AI-assisted interface work by replacing vague aesthetic prompting with product understanding, explicit design intent, coherent systems, and empirical review.

## The seven laws

### 1. Context is the first design material

The strongest UI depends on its audience, task, domain, content, constraints, platform, and risk. Do not begin by selecting a trendy visual style. Understand what must be communicated and what users must accomplish.

### 2. Design is a set of trade-offs, not a style preset

Density trades off with scanability; expressiveness with clarity; novelty with familiarity; motion with attention; flexibility with predictability. Make trade-offs intentionally and explain their consequences.

### 3. Hierarchy is the interface's argument

Every screen makes a claim about what matters. Typography, placement, scale, grouping, contrast, sequence, and interaction states must support that claim. Decoration cannot compensate for a confused argument.

### 4. Coherence lives across states and screens

A product is not one screenshot. Its identity and usability must survive navigation, errors, empty states, large datasets, mobile layouts, loading, permissions, and repeated workflows.

### 5. Systems make quality repeatable

Tokens, components, variants, content patterns, and usage guidance encode decisions. Good design-system engineering reduces accidental variation without eliminating justified local decisions.

### 6. Quality is observed in use

Rendered browser behavior, realistic content, keyboard interaction, assistive technology, responsive conditions, and user testing expose issues that code review and static mockups cannot.

### 7. Taste improves through accountable feedback

Record specific accepted corrections and why they matter. Do not turn every personal preference into a universal rule. Human approval governs the product's voice and trade-offs.

## What “premium” actually means

Premium is not synonymous with black backgrounds, serif headlines, glassmorphism, giant whitespace, or elaborate animation. It is the impression of intentionality: suitable typography, exact hierarchy, thoughtful interaction, reliable behavior, restrained detail, coherent materials, and respect for users' time.

## The anti-slop test

Before shipping, ask:

- Could this screen belong to almost any SaaS product? If yes, what product-specific structure, language, data, or interaction is missing?
- Are cards, gradients, pills, shadows, and icons doing actual work?
- Is the hierarchy visible before reading every word?
- Are data and content realistic?
- Can a user complete the actual task efficiently?
- Does the design system explain the choices?
- Has the rendered product been inspected?
