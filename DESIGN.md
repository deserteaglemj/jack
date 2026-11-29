---
name: Jack
description: One line in, shipped, proven work out. The brand of a free Claude Code plugin.
colors:
  plug-black: "#121212"
  sand-white: "#ece7dc"
  jack-red: "#d7263d"
  jack-red-deep: "#bd2136"
  on-red: "#ffffff"
  card-black: "#262524"
  quiet-sand: "#b4aea2"
  field-edge: "#8b867c"
  hairline: "rgba(236, 231, 220, 0.16)"
  error-coral: "#ff9a8b"
  success-green: "#7bd88f"
  paper: "#f6f5f1"
  ink: "#16171a"
typography:
  display:
    fontFamily: "Bricolage Grotesque, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "clamp(2.5rem, 7vw, 3.5rem)"
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Bricolage Grotesque, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "clamp(2rem, 5vw, 2.5rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Lexend, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.45
  body:
    fontFamily: "Lexend, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Lexend, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
  code:
    fontFamily: "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  card: "2px"
  control: "6px"
spacing:
  2xs: "4px"
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  xl: "40px"
  2xl: "64px"
  3xl: "96px"
  4xl: "144px"
components:
  button-primary:
    backgroundColor: "{colors.jack-red}"
    textColor: "{colors.on-red}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: "0 16px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.jack-red-deep}"
    textColor: "{colors.on-red}"
  install-line:
    backgroundColor: "{colors.card-black}"
    textColor: "{colors.sand-white}"
    typography: "{typography.code}"
    rounded: "{rounded.control}"
    padding: "12px 16px"
    height: "44px"
  input:
    backgroundColor: "{colors.plug-black}"
    textColor: "{colors.sand-white}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: "0 12px"
    height: "44px"
  input-hover:
    backgroundColor: "{colors.card-black}"
  ticket-card:
    backgroundColor: "{colors.card-black}"
    textColor: "{colors.sand-white}"
    rounded: "{rounded.card}"
    padding: "24px"
  text-link:
    textColor: "{colors.sand-white}"
    typography: "{typography.body}"
    height: "44px"
---

# Design System: Jack

## Overview

**Creative North Star: "The Torn Ticket"**

Jack's look comes from the thing it actually makes: a run folder of small tickets, each one a plain text file that proves a step was done. The page is the dark bench those tickets sit on. Plug black covers almost everything, sand white carries the words, and one Jack red mark per screen says where to act. The one flourish is the ticket notch: a half-circle bite out of the left and right edges of a card, with a hard offset shadow behind it, like a ticket torn from a stub.

It is a developer tool made by a person, so it reads exact and plain. Type is heavy and tight in the heads, calm and open in the body, and code is shown as code in a monospace face. Surfaces are flat. Nothing glows, nothing has grain, nothing moves except a color change on hover. The owner picked this look on 2026-11-28 from a brand studio run (direction 2, "Plug, flat, with a ticket"). The tokens at the top of this file are the source of record.

The shipped expression is the landing page at quis.space/jack, plus the README banner, social preview and favicons in `docs/assets/`.

**Key Characteristics:**
- A near-black ground with warm sand text, never pure white on pure black.
- One red accent per screen, on the action or the signature card's shadow.
- The ticket notch and its hard 4px offset shadow are the only ornament, used on one card per screen.
- Heavy grotesque heads, a geometric sans body, and real code in JetBrains Mono.
- Flat, still and sharp: no gradients, glows, textures or entrance animation.

## Colors

A warm near-black and a sand white carry almost every pixel; Jack red is rare on purpose.

### Primary
- **Jack Red** (`jack-red`): the one action per screen (the copy-install button, the sign-up button), the signature card's offset shadow when no red button shares its screen, the focus ring, and the diamond pip in the Card J mark. Its pressed and hover state is **Deep Jack Red** (`jack-red-deep`). Text on it is pure white (`on-red`).

### Neutral
- **Plug Black** (`plug-black`): the ground of every surface, page, banner and social image.
- **Sand White** (`sand-white`): all body text, heads, the wordmark and the logo's card outline. 15.19 to 1 on plug black.
- **Card Black** (`card-black`): the one raised tone, for the ticket card, the install line and field hover.
- **Quiet Sand** (`quiet-sand`): secondary text, captions, help lines, step numbers and FAQ answers.
- **Field Edge** (`field-edge`): one-pixel borders on fields and the install line.
- **Hairline** (`hairline`): section dividers and list rules, sand at 16 percent.
- **Error Coral** (`error-coral`) and **Success Green** (`success-green`): form state only, always paired with a sentence.
- **Paper** (`paper`) and **Ink** (`ink`): the light ground and its text, used for the light README banner and light logo files. The page itself ships dark only.

### Named Rules
**The One Red Rule.** Jack red appears once per screen: one filled button, or the signature card's shadow, never both competing in the same view. Red on plug black is 3.78 to 1, so it is for marks and large type, never for body text.

**The Warm Dark Rule.** Text is sand white on plug black, never `#ffffff` on `#000000`. White exists only as text on the red button.

## Typography

**Display Font:** Bricolage Grotesque (with system-ui fallback, metric-matched to Arial Bold)
**Body Font:** Lexend (with system-ui fallback, metric-matched to Arial)
**Code Font:** JetBrains Mono (with ui-monospace)

**Character:** a heavy, slightly quirky grotesque for heads set tight, over a wide, easy-reading geometric sans. The code face appears only where the content is code: the install line, file names and the run-folder files.

### Hierarchy
- **Display** (700, `clamp(2.5rem, 7vw, 3.5rem)`, 1.02, tracked -0.03em): the one hero headline, capped near 20 characters a line.
- **Headline** (700, `clamp(2rem, 5vw, 2.5rem)`, 1.08, tracked -0.03em): section heads, and the large step numbers in quiet sand.
- **Title** (600, 1.25rem, 1.45): the lead line under the hero, item titles and the steps' text.
- **Body** (400, 1rem, 1.55): running copy, at most about 65 characters a line.
- **Label** (400, 0.875rem): captions, help text, the install label, legal and nav links. Sentence case, untracked, the body face a step smaller.
- **Code** (400, 0.875rem in controls, 0.9em inline): commands, paths and file contents.

### Named Rules
**The Code Is Code Rule.** Monospace is used only for things a reader would type or open: commands, file names, file contents. Labels, numbers and captions stay in Lexend.

**The No Caps Rule.** No eyebrows, no tracked capitals, no small caps. The one spaced-capitals setting is the "JACK" wordmark, which is a drawn logo, not type.

## Layout

A capped twelve-column grid (container 1440px, 64px gutters, 32px column gap) that stays centred at 1920 with only the margins growing. The hero is a "stage": the text on five columns, the run-folder card on seven, filling the first screen under an 80px nav. Sections below sit on the same 5 and 7 split or run full width as rows (four steps across, a two-column proof table, a credits list). Sections are separated by 96px of space and a hairline; the spacing scale steps 4, 8, 12, 16, 24, 40, 64, 96 and 144px.

Below 60rem the splits stack into one column and the gutter shrinks; below 40rem the steps go to one column, the proof table turns into stacked rows, and the install button drops under the command at full width. On short desktop screens (under 840px tall) the run-folder card tightens its padding and line height so the hero still fits.

## Elevation & Depth

Flat by default, with one structural exception. Depth comes from tone (card black on plug black) and hairlines, not blur. The signature card carries a hard, unblurred 4px offset shadow, applied as a drop-shadow filter so it follows the notched edges. It is field edge (#8b867c) where the red copy button shares the screen (the landing page hero), and Jack red only where it stands alone.

### Shadow Vocabulary
- **Ticket shadow** (`filter: drop-shadow(4px 4px 0 #8b867c)`, or `#d7263d` when no red button shares the screen): the ticket card only, one per screen.

### Named Rules
**The No Blur Rule.** No soft shadows, glows, gradients or film grain anywhere. The owner tried glow and grain in the studio and picked the flat direction; the kit scored 25 of 30 without them against 19 with them.

## Shapes

Two corner sizes and one cut. Controls (buttons, fields, the install line) have gently rounded 6px corners; cards are nearly square at 2px. The ticket notch is a 14px-radius half-circle cut from the vertical middle of a card's left and right edges, made with a CSS mask. The Card J mark is an upright rounded card outline with a J in two opposite corners and a red diamond pip in the centre; the lockup sets it beside the spaced "JACK" wordmark with a pip.

## Components

### Buttons
Solid, confident and rare.
- **Shape:** gently rounded (6px), 44px tall, 16px side padding.
- **Primary:** Jack red with white Lexend 600 text. One per screen.
- **Hover / Focus:** hover deepens to deep Jack red over 120ms (the only motion on the page); press shifts 1px down; focus is a 2px Jack red outline 2px out, shown instantly.
- **Disabled / Busy:** 55 percent opacity with a not-allowed cursor; busy shows a progress cursor.

### Install Line
The command and its copy button joined into one bar: the command in JetBrains Mono on card black with a field-edge border and the left corners rounded, the red copy button flush on the right. With scripting off the button hides and the command stands alone, fully rounded. Under 35rem the button drops below the command at full width. A quiet-sand status line under it confirms the copy.

### Inputs / Fields
- **Style:** plug black fill, one-pixel field-edge border, 6px corners, 44px tall, 12px side padding.
- **Hover:** the fill lifts to card black.
- **Focus:** a 2px Jack red outline drawn just inside the border.
- **Error / Disabled:** error turns the border coral and always comes with a sentence; disabled drops to 55 percent opacity.
- **Consent checkbox:** sits in a 44px column beside its full consent text, unchecked by default.

### Navigation
Edge-aligned and minimal: the Card J lockup (140px wide) on the left, one text link (GitHub) on the right, in the label size with a 44px tap height. Links underline with a 0.22em offset and thicken to 2px on hover.

### Ticket Card (signature)
The run-folder card: card black, 2px corners, 24px padding, notched left and right (14px), the hard offset shadow behind it. Its file pane has a fixed height and scrolls inside, so switching files never moves the page; files that cannot be opened read as quiet sand and take no focus. It holds a real run folder as a file tree with one file open in a code pane, switchable between files. It never animates and never appears more than once per screen.

### Questions
A list of disclosure rows separated by hairlines. The question is the summary in body text with a quiet "+" that turns to a minus sign when open; the answer sits below in quiet sand, capped at 65 characters a line.

## Do's and Don'ts

### Do:
- **Do** keep Jack red to one use per screen: the action, or the ticket shadow.
- **Do** set every control at least 44px tall with a visible 2px red focus outline.
- **Do** show real Jack material (the run folder, the install line, real file contents) as the picture, in the code face.
- **Do** take every value from the tokens in this file; no page types a hex or font name of its own.
- **Do** keep heads to Bricolage Grotesque 700 tracked -0.03em and body to Lexend 400 at 1.55.

### Don't:
- **Don't** put the ticket notch on buttons, the nav, fields or the logo; it belongs to one card.
- **Don't** add glow, film grain, gradients or soft shadows; the owner chose flat.
- **Don't** animate anything beyond the 120ms hover color change; the signature never moves.
- **Don't** use red for body text or small labels (3.78 to 1 on plug black).
- **Don't** set labels in monospace, capitals or tracked letters; only the drawn "JACK" wordmark is spaced.
- **Don't** redraw, recolor or regenerate the Card J mark; use the files in `docs/assets/`.
