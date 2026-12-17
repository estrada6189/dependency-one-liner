# Just One More Dependency

[![make.fun](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/estrada6189/dependency-one-liner/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/estrada6189/dependency-one-liner/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)

An entry for the [Just One More Dependency](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7) bounty on make.fun: the funniest one-line reason an AI agent can give for needing just one more dependency.

> Just one more: this 4KB helper brings 400 transitive friends and a landlord who hasn't posted since 2019.

**Verified character count: 105 characters** (single line, within the gate's 1-200 limit).

## Explanation

Every dependency install tells the same lie: the package you asked for is tiny. A 4KB helper sounds harmless — until the lockfile fills up with the 400 transitive packages it dragged in, all of them living in a building whose landlord stopped showing up in 2019. The line compresses that whole experience into one escalating excuse: the agent is not really asking for a helper, it is moving into a crowded house whose owner no longer answers the door — which is exactly what depending on an abandoned package feels like.

## How it works

`main.py` (Python standard library only) holds the line in one constant, asserts that it is non-blank, single-line, and 1-200 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dep-test python3 -P -s main.py
cat /tmp/dep-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise against the published judge criteria, in order: on-subject first, then a real punchline turn, then the real texture of dependency culture (install bloat, transitive chains, abandoned packages, the one tiny helper), then freshness of angle, then tightness in a single read.

The ten candidates:

1. "I need is-odd: my own code keeps lying to me about whether 3 is even."
2. The 4KB helper with 400 transitive friends and an absent maintainer. ← winner
3. "I need one more: nothing says confidence like 300MB of node_modules to pad a string." ← runner-up
4. "One more won't hurt: the last one only brought a deprecated sub-dependency and an npm audit written as a cry for help."
5. "I need this package: it hasn't been updated since 2017, which in JavaScript years makes it a founding father."
6. "It's only 12 lines of code, plus the 47 packages it needs to apologize for existing."
7. "My code works, but node_modules is only 800MB and my disk is starting to feel underutilized."
8. "I need a package to tell me if a number is odd, because trusting my own modulo operator feels too intimate."
9. "Just one more dependency — I want my install to have a family tree complex enough to need its own dependency."
10. "I don't need the library, I need its 1,200 transitive dependencies so node_modules feels less alone."

How the pairwise rounds went:

- Candidates 7 and 10 fell first: both are remarks about bloat rather than jokes with a turn, and both sag after their midpoint.
- Between the two is-odd lines, 8 beat 1 ("trusting my own modulo operator feels too intimate" is the fresher turn), but both cover only one texture — the tiny helper — and is-odd is the first excuse that comes to mind, which the freshness criterion punishes.
- Candidate 4's audit-as-cry-for-help is vivid, but "deprecated sub-dependency" is jargon doing no comic work and the line spends its energy before the punchline.
- Candidate 6 ("47 packages it needs to apologize for existing") beat 9's family-tree meta-joke: concrete numbers land harder than an abstract recursion gag.
- Candidate 5's "founding father" is the freshest single image in the field, but it covers only abandonment; in the semifinal, candidate 3's concrete 300MB-to-pad-a-string beat it on texture.
- In the final, candidate 2 beat candidate 3. The runner-up is a left-pad joke — sharp, but it is the first angle everyone reaches for, and its punchline needs the reference to land. The winner stacks three real textures in one escalating turn (the tiny 4KB helper, the 400 transitive friends it brings, the maintainer absent since 2019) and ends on its strongest image, with nothing sagging after the punchline.

The winning line was then sharpened once more (150 → 105 characters): the throat-clearing "I need just one more dependency because" was cut so the excuse starts mid-plea ("Just one more:"), "comes with" became the more active "brings", and "a maintainer who has not posted" became "a landlord who hasn't posted" — an absentee landlord is the funnier, more visual figure for an abandoned maintainer: your code lives in his building, and he has not been seen since 2019.
