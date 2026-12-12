---
name: eval-ai-feature
description: "Plan and prove the quality of a feature built on a language model (summaries, chat, extraction, agents): check the problem suits AI and what a wrong answer costs, set numeric success criteria (quality, safety, latency, cost, abstention), log traces, run error analysis on about 100 real or realistic cases, write one pass/fail eval per top failure mode and align any LLM judge with human labels, design for wrong answers, and keep evaluating after launch. Use when a solution includes an LLM, when asked for evals, an LLM judge, AI quality, hallucinations, prompt changes, or \"is the AI good enough to ship?\"."
license: MIT
---

# AI feature evals: prove the answers are good, then keep proving it

A feature built on a language model can work in the demo and fail on real inputs. Evals are how a product engineer knows "how you knew the output was good". The method follows Hamel Husain and Shreya Shankar (error analysis first), Eugene Yan (product evals with aligned judges), Anthropic's and OpenAI's guidance (success criteria, task-specific evals), and Teresa Torres (evals as a weekly discovery habit).

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The target problem and pitch (`frame-problem`, `shape-solution`).
- Real inputs: production data you may use with consent, or realistic samples you can build.
- The person who knows what a good answer is (often you, or a domain expert): one owner of the quality bar.

## Steps

1. **Is it AI-shaped?** Say why a model helps here, what happens when it is wrong, and who catches the error. High-stakes errors with no human check call for a narrower feature or no model. Done when the cost of a wrong answer is written.
2. **Success criteria with numbers**, several at once (Anthropic): task quality on a test set, safety (harmful or private output), latency (the 95th percentile and time to first token), cost per task, and the abstention or refusal rate where "I don't know" is allowed. Starting numbers marked "(guess)" are fine; fix them before reading results.
3. **Prototype and trace.** Use an off-the-shelf model first. Log every input, prompt, retrieved context and output from day one, and tell users their data is logged.
4. **Error analysis.** Read about 100 diverse traces (real, or realistic inputs built along explicit dimensions: length, language, edge cases, adversarial inputs). Write a free note on what went wrong in each, then group the notes into failure modes and count them. Stop when new traces add no new mode. Done when you have a counted list of failure modes.
5. **One eval per top failure mode.** Prefer code checks (format, a required field, a forbidden phrase, a citation that exists). Where judgement is needed, one LLM judge per failure mode, answering pass or fail, not a 1 to 5 score. Align it with human labels: label a set with enough failures in it (Eugene Yan suggests 200 or more samples, 50 to 100 of them failures), keep a part aside, and report how many real failures the judge catches and how often it agrees with people. A different model grades than the one that answers.
6. **Design for wrong answers** (Microsoft's guidelines for human-AI interaction, Google PAIR): say what the feature can do and how well; make the output easy to dismiss, edit and correct; show sources when the answer comes from documents; offer a fallback when the model fails or abstains. A chat box is not the default interface.
7. **Ship to an opt-in beta behind a flag** (`ship-and-learn`). Product metrics: task success, accept, edit, regenerate and dismiss rates, explicit feedback, abstentions, latency, cost per task; guardrails on safety and escalations. These go into the metrics plan.
8. **Keep evaluating.** Every prompt, model or retrieval change runs the eval set before release. Review a sample of new traces every week or two; a new failure mode becomes a new eval. A 100% pass rate means the evals have become too easy.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/ai-evals-<feature>.md`, and keep the eval cases in the code repository.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- Judging by a few demos. Read 100 traces and count failure modes.
- Generic scores (helpfulness, text-overlap metrics) or public benchmarks as the quality signal. Evals for your task and your failure modes.
- An LLM judge with a 1 to 5 scale and no human check. Pass or fail, aligned on human labels.
- Buying an eval tool before reading the data. Read first; the tool can come later.
- Evals written after launch, once. Before launch, and on every change.
- Optimising latency or cost before quality is known. Quality first.
- Logging users' data without telling them. Say it, and keep only what you need.

## Ready for the next step when

- [ ] The cost of a wrong answer is written; the feature is AI-shaped.
- [ ] Success criteria have numbers for quality, safety, latency, cost and abstention.
- [ ] Traces are logged with consent; about 100 were read; failure modes are counted.
- [ ] Each top failure mode has a code check or an aligned pass/fail judge, with its agreement reported.
- [ ] The interface lets people dismiss, correct and check the output, with a fallback.
- [ ] The eval set runs on every prompt, model or retrieval change; traces are reviewed on a schedule.
- [ ] The decision is logged. No beta before the evals pass on the current prompt and model.

## Worked example

Not yet run on a real feature; an illustration. Summaries of long support threads for a helpdesk. A wrong summary costs a reply that misses the customer's real request. Criteria: 90% of summaries keep the customer's latest request and any promised date (guess); no personal data that was not in the thread; 95th percentile under 4 seconds; cost per summary under one cent (assumption, check the provider's prices). Error analysis on 100 threads from the team's own inbox finds three modes: the latest request is lost in long threads, internal notes leak into the summary, dates are invented. Evals: a code check that every date in the summary exists in the thread; a pass/fail judge for "keeps the latest request", aligned on 200 labelled threads.

## Next step

Put the product metrics into `plan-metrics`, and release the beta with `ship-and-learn`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/eval-ai-feature/](../../evals/eval-ai-feature/).
