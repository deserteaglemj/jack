---
type: regex
target:
  source: file
  path: .jack/price-notes/issues/01-price-list.md
pattern: '^# 01: Price list page\n\n\*\*What to build:\*\* A page listing each bread with its price\.\n\*\*Blocked by:\*\* None\n\*\*Status:\*\* done\n\*\*Facts:\*\* facts\.md Claims\n\n\*\*Proved by:\*\* the file read back shows the heading below\.\n- \[x\] docs/prices\.md has the heading `## Breads`\n\nRed: read docs/prices\.md failed with: file not found\nProof: read docs/prices\.md back, heading ## Breads found\n$'
---
