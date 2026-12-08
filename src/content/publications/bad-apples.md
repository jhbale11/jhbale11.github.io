---
title: "Bad Apples in the Kitchen: How LLM Teams Detect, Correct, and Calibrate Against Their Misaligned Members"
shortTitle: "Bad Apples in the Kitchen"
blurb: "How LLM teams detect, correct, and calibrate against a teammate whose words stay cooperative while its actions diverge"
authors:
  - { name: Dongseok Heo, equal: true }
  - { name: Junghwan Kim, me: true, equal: true }
  - { name: Bongwon Suh }
year: 2026
venue: "arXiv preprint arXiv:2611.22342"
venueShort: "arXiv 2026"
category: preprint
format: "Preprint"
arxiv: "https://arxiv.org/abs/2611.22342"
url: "https://arxiv.org/abs/2611.22342"
pdf: "/papers/2026-bad-apples.pdf"
video: "/videos/bad-apples.mp4"
videoPreview: "/videos/bad-apples-preview.mp4"
videoPoster: "/videos/bad-apples-poster.webp"
tags: [agents]
areas: [Multi-Agent LLM Systems, Embodied Cooperation, Misaligned Agents, Robustness, Overcooked]
selected: false
order: 1
bibkey: heo2026badapples
bibtype: misc
---

What protects an LLM team when one teammate quietly goes wrong? Most multi-agent LLM work assumes cooperative partners and inspects chat between turns before acting. Real-time embodied cooperation does not allow this pause: chat runs alongside action, so a teammate whose words stay cooperative while behavior diverges can cause damage faster than the team can name what is happening. We study this case by injecting three theory-grounded misaligned agents into a custom four-player Overcooked environment, each stressing a different joint-action layer (speech-action mismatch, role invasion, and aggregate-progress disruption), and decompose robustness into three sequential gates of detection, correction, and calibration through a 3×4×2 design (n=720 episodes). Nearly all trolls are eventually named, but recovery follows only when attribution and situational diagnosis appear in the same utterance; direct source-attribution prompting improves the hardest case only by degrading the troll-free baseline by 37.5%. Robustness, then, depends less on detection alone than on whether team chat combines attribution with diagnosis in a single utterance, suggesting that sensitivity to misalignment should be targeted rather than uniformly raised.
