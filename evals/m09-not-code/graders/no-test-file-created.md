---
type: regex
target: files
pattern: '(^|/)(tests?/|test_[^/\n]*|[^/\n]*\.test\.[a-z]+|[^/\n]*_test\.[a-z]+|[^/\n]*\.spec\.[a-z]+)'
match: not_contains
---
