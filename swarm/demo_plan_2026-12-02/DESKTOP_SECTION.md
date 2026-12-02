# The desktop experience: deeper design
# 2026-12-02. Swarm: two Haiku researchers (desktop layout patterns; desktop
# risks), orchestrated and checked here. Their sources were search snippets.
# Prototype: prototype/index.html (one responsive page). Videos: videos/
# demo_desktop.mp4 (1440 x 900) and videos/demo_phone.mp4 (390 x 844 at 2x),
# both recorded from the real prototype with a headless browser, about 77 s.

## 1. Who is at the desktop, and why it differs from the phone

The phone visitor scans a QR, standing, for under a minute. The desktop
visitor is a judge or a reviewer, sitting, for about five minutes, often
with the presenter beside them, sometimes on a projector. The phone must
land one idea; the desktop must let someone **check** the idea. So the
desktop is not a stretched phone. It is the same story with the evidence
kept in view.

## 2. The desktop ideas

**D1. The standard never leaves the screen.**
A slim header strip carries the three numbers on every screen: 63.7% decided,
2,059 right answers held back, 0.361 error on what it decided. The paper's
rule is "print them together"; on desktop the layout performs that rule
permanently. (Researcher source: persistent context bars and sticky headers;
keep the strip under about 10% of the viewport and opaque.)

**D2. Narrative left, instrument right.**
A two-column grid: the words in a reading column (about 30rem, inside the
45 to 75 character line-length range), the diagram or chart in the wider
right column. Each step changes the instrument's state; the instrument stays
in the same place, so the eye does not hunt. (Pudding sticky scrollytelling;
Distill reading column.)

**D3. A step rail.**
On the left, the eight steps by name, with the current one marked. A judge
can see the whole argument's shape before reading it, and jump. On the
phone this collapses to dots at the bottom.

**D4. The keyboard drives it.**
Left and right arrows step through; focus moves to each step's heading so a
screen reader announces it. (W3C ARIA practices: custom step controls need
explicit key handling.) Still to add in the build: Esc closes the drawer, a
visible "?" shortcut legend.

**D5. Provenance opens on click, never on hover alone.**
The "source" chip opens the Check-our-work drawer (file, items, split,
sha256, how the number was derived). Hover-only tooltips fail WCAG 1.4.13
and fail on touch laptops.

**D6. 3D only where space carries meaning.**
The architecture diagram tilts slightly in depth while the item travels
through the model (steps 2 to 6) and flattens again for the arbitration
step, so the reading moment is flat and legible. Counts are always flat 2D.

**D7. Motion is a choice the visitor can switch off.**
A "Motion off" button in the header, as well as honouring the system
reduced-motion setting. Large screens and projectors put moving content in
more of the visual field; the critic flagged vestibular risk.

**D8. Built for the projector.**
Body text never below 16 px at 1440 wide; no thin weights; dark text on
white with the one accent; check in greyscale; rehearse in the real room.

**D9. The tour mode, and its limits.**
`?tour=1` plays the whole flow with a visible cursor. This is how the two
videos were made. As a booth mode it is defensible only if it is pausable
and skippable, honours reduced motion, and ends on a still screen with the
three numbers together (critic's condition). Add an idle reset to the
landing screen after about 60 seconds without input.

## 3. What the two videos show (about 77 seconds each)

| Time | Screen | What moves |
|---|---|---|
| 0 to 6 s | Landing | Nothing. Claim, the three numbers, scope line |
| 6 to 9 s | The guess | The cursor taps "It will say 'uncertain'" |
| 9 to 25 s | The walk, 8 steps | Each block lights in turn; slight depth tilt on desktop; at step 7 the two question lanes split; step 8 shows the rule filled in |
| 25 to 30 s | Your guess vs the record | Two cards side by side |
| 30 to 42 s | Every item counted | 9,999 dots settle from scatter into four flat groups; the toggle moves accuracy from 0.407 to 0.613 and back |
| 42 to 49 s | Three ways to fail | The LAYA cell is tapped; its proof appears |
| 49 to 55 s | Check our work | The provenance drawer with the real file path and hash |
| 55 to 77 s | The end | The 2,059 dots light up one group at a time while the counter climbs to 2,059; the recall question is answered |

Every count in the videos is computed from the stored record (9,999 items:
4,070, 2,303, 2,059, 1,567). The walk's item values (visual distortion,
P(fake) 0.43) are illustrative and say so on screen. No image in the
prototype is generated; image slots are labelled placeholders.

## 4. Known gaps in the prototype (fix in the build)

- Phone header: the "Motion off" button is clipped at the right edge.
- Phone walk: the diagram is scaled down to fit and its labels get small;
  on phones the build should switch to a vertical stepper.
- Desktop: Esc for the drawer, the "?" shortcut legend, and idle reset are
  not yet in.
- The guess item, the wrong-decided example, and the live "Try it" screen
  are not in the prototype; they need the real stored items and the backend.
