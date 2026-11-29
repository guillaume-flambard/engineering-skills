---
name: j-events
description: Quality case for map-journeys, scored with and without the plugin.
tags: [map-journeys]
runs: 1
max_turns: 14
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Our team wants one view of the product as each kind of user goes through it, something we can show the back-end team and that stays up to date as the app changes. Set it up.
The app is a React web app for local events, run locally with `pnpm dev` on fixture data. Routes: `/`, `/events`, `/events/:slug`, `/events/:slug/register`, `/account/tickets`.
The decision log `docs/decision-log.md` has two entries so far, titled "An event card shows the date before the title" and "Registration asks only for name and email".
Two kinds of user: a visitor with no account who wants to know what is on this weekend, and a registered attendee who wants to find their ticket on the day.
