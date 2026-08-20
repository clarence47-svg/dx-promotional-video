# Acceptance Cases

These cases are used to check whether an agent applying this skill makes the right production decisions.

## Case 1: Exact message text

**Input:** Four employee shots plus a PNG bubble reading “您有一条新消息”. User asks all four to receive the same message.

**Expected:** Reuse the supplied bubble as the only notification element. Do not instruct the model to regenerate the Chinese sentence.

## Case 2: Overloaded 5-second shot

**Input:** Expert exits meeting room, walks corridor, talks to colleague, enters office, sits, opens laptop, starts operating UI in 5 seconds.

**Expected:** Recommend splitting into at least two shots or leaving location transition to editing. Do not pack all actions into one prompt.

## Case 3: Leader dialogue

**Input:** 7-second leader digital-human clip; user wants first and last second silent.

**Expected:** 0–1 s hold, 1–6 s speech, 6–7 s hold; stable frontal composition; no auto subtitles.

## Case 4: UI screenshot transition

**Input:** Database screen should become a supplied TeleAgent product screenshot.

**Expected:** Treat the supplied screenshot as final UI/end frame. Animate transition/zoom; do not regenerate page text.

## Case 5: 2×2 montage aspect ratio

**Input:** Final 16:9 canvas with equal four-panel grid.

**Expected:** Explain that equal quadrants in a 16:9 master are approximately 8:9, so the prompt must specify crop, letterbox, or a non-equal layout if 16:9 source framing is used.

## Case 6: Mascot interaction

**Input:** One mushroom mascot peeks behind a monitor, jumps to desk, points at a page.

**Expected:** Define one continuous short path, keep one mascot, preserve appearance, forbid duplicate/morphing/penetration.
