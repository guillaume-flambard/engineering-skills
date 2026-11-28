---
name: h-brief
description: Quality case for problem-brief, scored with and without the plugin.
tags: [problem-brief]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Engagement is dropping in our language-learning app and the PM says we need gamification (badges, streaks). Before we build anything, frame the real problem. The data is below. Write the result as a markdown document.

# Context: Parlo (language-learning web and mobile app, 52,000 monthly active learners)
- Weekly active learners: 21,000 in May, 17,500 in October.
- Day-7 retention of new learners: 24% in May, 19% in October. In August we made the placement test mandatory.
- Lessons started per active learner per week: 3.1 in May, 3.0 in October.
- App store reviews (last 3 months), excerpts: "placement test is way too long", "I quit at the placement test",
  "love the lessons", "please add streaks like Duolingo", "audio exercises don't work offline".
- No interviews done this quarter.
