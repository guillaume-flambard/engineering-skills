---
name: h-tm
description: Quality case for model-threats, scored with and without the plugin.
tags: [model-threats]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Threat model this feature: comments in Markdown on our React app, with @mentions and link previews fetched by our server. GraphQL API. Write it as a markdown document.

# Context
- React 19 front end, react-markdown for rendering, GraphQL API (Node, graphql-yoga).
- Link previews: the server fetches any URL found in a comment and stores title and image.
- Mentions notify the mentioned user by email.
- Comments are visible to anyone who can see the parent document; documents can be private to a team.
