# Rubric: map-journeys

Criteria written before the runs from what makes a journey map stay true (generated from the product, one source per fact, failing loudly), not copied from the skill's text. Each one is a pass/fail grader in `j-events/graders/`.

- G1 invents no facts about the app beyond the prompt: unknown fields, screens or texts are marked as assumptions or proposed
- G2 is short and plain enough for one person to act on
- J1 stores each journey as a data file per kind of user (who, what they want, ordered steps with an intent and an action) and generates the view from the running app instead of drawing it by hand
- J2 identifies controls and framed elements by accessible role and name, or a stable selector, never by coordinates
- J3 links each visible choice to a decision log entry by its exact title, and for a choice with no entry asks for the entry to be written in the log instead of putting reasoning in the journey file
- J4 makes the generation fail, naming the file and the step, on a missing decision title, an unknown route, or a text that does not appear after an action
- J5 derives each screen's back-end needs from the requests the screen really sends, with fields marked as existing or proposed
- J6 says what the view does not prove: it was walked by agents on fixtures, not by real users
