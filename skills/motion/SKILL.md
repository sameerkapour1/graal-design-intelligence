---
name: motion
description: Design purposeful interface motion, micro-interactions, transitions, and animation systems that clarify causality and hierarchy while respecting performance, accessibility, and reduced-motion preferences.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Motion Design

## Principle

Motion must communicate something: state change, spatial relationship, continuity, feedback, hierarchy, or delight that fits the product. If it does not improve understanding or emotional fit, remove it.

## Procedure

1. Identify the user trigger and the state change.
2. Define what should move, what remains anchored, and why.
3. Choose the lightest technique: CSS transition, keyframes, Web Animations API, or a framework library such as Motion.
4. Use consistent duration and easing families. Keep small feedback fast; use longer transitions only when spatial continuity needs explanation.
5. Avoid animating large expensive properties where transform/opacity can communicate the change.
6. Keep motion interruptible and avoid delaying task completion.
7. Respect `prefers-reduced-motion`; remove parallax, large spatial travel, and nonessential movement where requested.
8. Ensure state changes are also understandable without motion.
9. Test on lower-powered devices, under CPU/network constraints, and with keyboard/touch input.
10. Measure performance and remove animation that causes layout thrashing, jank, or unnecessary bundle cost.

## Review checklist

- Is the cause/effect relationship clear?
- Does the motion preserve spatial continuity?
- Is the direction consistent with platform conventions?
- Does animation delay or distract from the task?
- Is there a reduced-motion alternative?
- Is the motion meaningful at all?

## Output

Document trigger, start/end state, duration/easing, property, reduced-motion behavior, and implementation/test notes. Consult Emil Kowalski's public skills and Motion's official docs as optional references; do not copy example motion blindly.
