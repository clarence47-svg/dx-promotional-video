# LibTV Prompt Playbook

## 1. First-pass storyboard extraction

Convert every screenplay row into this compact internal record before writing the prompt:

- **Purpose:** what the audience should understand or feel.
- **Duration:** total seconds and usable action window.
- **Subjects:** who/what must stay consistent.
- **Scene:** office, meeting room, corridor, field site, etc.
- **Opening state:** exact pose/composition at frame 1.
- **Primary action:** the one action the model absolutely must get right.
- **Secondary action:** optional reaction or small supporting motion.
- **Camera:** static / push-in / follow / pan / orbit; normally choose one dominant behavior.
- **Transition:** how the shot exits.
- **Text/UI:** exact or decorative? supplied asset or generated?
- **End frame:** whether the next shot needs a clean match.

If the screenplay is poorly written, preserve its business intent but simplify its cinematography. Do not silently change the requested story outcome.

---

## 2. Asset binding

Every asset should be named by function, not merely “image 1”. Recommended wording:

> Use Reference A as the sole character-identity reference. Use Reference B as the scene and composition reference. Use Reference C as the only source for the notification bubble; reproduce it as an animated overlay without changing its text, icon, color, or layout. Use Reference D as the final full-screen poster and end-frame reference.

### Reference priorities

1. **Identity reference** controls face, hair, clothing, age impression, body proportions.
2. **Scene reference** controls spatial layout, furniture, light, environment.
3. **Start-frame reference** controls exact opening composition.
4. **End-frame reference** controls exact landing image.
5. **UI/text/logo reference** controls wording and graphic design.
6. **Pose reference** controls gesture only; it must not overwrite identity.

If references conflict, say which one wins.

---

## 3. Text, logo, UI, and posters

### Exact Chinese text

Avoid free generation whenever correctness matters. Preferred order:

1. supplied image asset containing the exact text;
2. supplied UI/poster screenshot used as a stable texture or end frame;
3. add text in editing;
4. free generation only if the text is visually non-critical.

Do not write contradictory instructions such as “generate a WeChat bubble with this exact sentence” and “never produce wrong characters”. If a bubble asset exists, say:

> Use the supplied notification bubble as the only notification element. Do not regenerate, redesign, rewrite, or translate it. Only animate scale, position, opacity, and glow.

### UI animation

For dense dashboards or TeleAgent pages:

- preserve layout;
- animate highlight, scan light, scroll, cursor, or camera zoom;
- do not ask the model to invent new tables or text;
- when transitioning to the UI, let the supplied screenshot gradually occupy the full screen.

### Posters

If a final poster exists, make it the target frame:

> The transition must resolve into the supplied poster as a stable, full-screen image. Do not reconstruct the poster from scratch.

---

## 4. Shot complexity budget

A short generated shot becomes unstable when too many things change simultaneously.

### Safe 5-second shot

- one location;
- one or two people;
- one primary action;
- one small reaction;
- one camera behavior;
- no exact generated text.

### High-risk 5-second shot

- person enters room;
- changes camera angle;
- starts conversation;
- sits down;
- opens laptop;
- UI changes;
- mascot appears;
- poster transition.

Split high-risk sequences into separate generations or leave the transition/composite to editing.

---

## 5. Camera rules

### Static

Use when lip-sync, UI fidelity, identity, or hand actions matter most.

> Camera remains locked. No pan, tilt, orbit, zoom, reframing, or shake.

### Slow push-in

Use when ending on a screen/poster or emphasizing a leader.

> Keep the camera stable for the opening action, then begin one smooth slow push-in during the final third.

Do not declare the camera “completely fixed throughout” and later request a push-in.

### Follow shot

For walking:

> Gimbal follow from behind or rear three-quarter angle, constant subject distance, no sudden angle switch.

If the script wants several insert close-ups, generate them separately rather than asking one shot to spontaneously cut among feet, documents, signs, and faces.

---

## 6. Dialogue / digital human

For a 7-second clip with 5 seconds of dialogue:

- 0.0–1.0 s: silent stable look to camera;
- 1.0–6.0 s: speech with restrained mouth/head/eye motion;
- 6.0–7.0 s: silent hold.

For long corporate sentences, increase total duration instead of forcing unnaturally fast speech.

Prompt rules:

- exact spoken line in quotation marks;
- natural Mandarin, steady pace;
- minimal hand gesture;
- stable frontal medium or medium-close shot;
- preserve face and clothing;
- forbid automatic subtitles unless requested.

---

## 7. Split-screen patterns

### 2×2 four-panel montage

A 16:9 canvas split equally into 2×2 produces four approximately 8:9 regions, not four 16:9 regions. Use 16:9 source shots only when the crop, letterboxing, or non-equal layout is explicitly planned.

Lock the mapping:

- top-left = A;
- top-right = B;
- bottom-left = C;
- bottom-right = D.

If all panels receive the same notification, reuse one supplied bubble asset. Do not ask the model to invent four separate notification designs.

For a transition to a poster:

1. stable four-panel opening;
2. synchronized overlay/bubble;
3. small synchronized reactions;
4. shared information-flow or center convergence;
5. supplied poster replaces the full frame;
6. stable hold.

---

## 8. Mascot + live-action

Treat mascot animation like a simple stunt path.

Example path:

1. mascot peeks from behind monitor;
2. jumps once to desk;
3. lands and steadies;
4. performs one clear gesture;
5. exits or points to target.

Keep one mascot only. Preserve cap/body/face colors and proportions. Avoid teleportation, body stretching, duplicate limbs, or object penetration.

If the mascot interacts with a real leader, keep the leader’s body motion minimal so identity remains stable.

---

## 9. Corporate style language

Useful positive style terms:

- realistic Chinese enterprise office;
- clean bright daylight;
- restrained cool blue-white corporate palette;
- documentary corporate promo photography;
- stable gimbal / tripod cinematography;
- natural restrained performance;
- subtle technology glow;
- professional, trustworthy, calm.

Avoid overusing “cyberpunk”, “neon”, “explosion”, “glitch”, and dense particles unless the script explicitly needs them.

---

## 10. Negative constraints by failure type

### Identity

- no face swap;
- no hairstyle change;
- no clothing change;
- no age drift;
- no duplicate people.

### Anatomy

- no extra fingers;
- no missing fingers;
- no hand deformation;
- no limb penetration;
- no body morphing.

### Text/UI

- no new text;
- no garbled text;
- no logo redesign;
- no duplicated logo;
- no UI layout drift;
- no poster reconstruction.

### Camera/scene

- no shake;
- no sudden zoom;
- no random reframing;
- no background warping;
- no object teleportation.

Do not dump every negative constraint into every prompt. Include the failure classes that are actually relevant to the shot.
