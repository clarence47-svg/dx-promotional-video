# Example: Four-panel notification to full-screen poster

## Input situation

- Four employee end frames; 16:9 sources are acceptable only with an explicit crop, letterbox, or non-equal-grid decision for the 2×2 target.
- One pre-rendered notification bubble containing exact Chinese text.
- One final FDE poster.
- Desired output: 5-second, 16:9, 2×2 montage; all employees receive the same notification; transition to poster.

## Production decision

Do not ask the model to generate notification text. Reuse the bubble graphic as the only notification overlay. Treat the poster as the final frame, not as something the model reconstructs.

## Prompt

Use References A–D as the four employee end-frame references and arrange them in a fixed 2×2 grid: A top-left, B top-right, C bottom-left, D bottom-right. Use Reference E as the **only notification-bubble graphic**; preserve its icon, exact Chinese wording, colors, transparency, glow, and red alert dot. Use Reference F as the final full-screen poster and end-frame reference.

Generate a 5-second, 16:9 realistic corporate promotional video. The opening frame is a stable 2×2 split screen. Each employee makes only tiny natural breathing and eye movements.

**0.0–1.4 s:** Keep all four panels stable.

**1.4–2.4 s:** The same supplied notification bubble appears in all four quadrants almost simultaneously with a restrained scale-up and fade-in. Do not redraw or rewrite the bubble. Employees make small natural reactions toward the notification.

**2.4–4.0 s:** The four supplied bubbles emit a restrained blue-white information-flow effect. The four quadrants begin a synchronized clean convergence toward the center. No glitch, fragmentation, or random UI.

**4.0–5.0 s:** Resolve cleanly into Reference F as a full-screen poster. The poster must match the reference layout and remain stable for the final second.

Camera/composition stays fixed during the four-panel section. Overall style is clean, bright, professional, restrained enterprise technology. Preserve each employee’s identity, clothing, scene, and quadrant. Avoid garbled text, regenerated notification graphics, duplicated people, face drift, hand deformation, grid misalignment, poster reconstruction, or background warping.
