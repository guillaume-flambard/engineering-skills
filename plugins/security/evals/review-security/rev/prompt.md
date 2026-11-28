---
name: rev
description: Quality case for review-security, scored with and without the plugin.
tags: [review-security]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Review this diff for security before I merge it. Write it as a markdown document.

# Context
Diff (React 19 + GraphQL client):

```diff
-import ReactMarkdown from 'react-markdown'
+import ReactMarkdown from 'react-markdown'
+import rehypeRaw from 'rehype-raw'
 export function Comment({ body }: { body: string }) {
-  return <ReactMarkdown>{body}</ReactMarkdown>
+  return <ReactMarkdown rehypePlugins={[rehypeRaw]} urlTransform={(u) => u}>{body}</ReactMarkdown>
 }
+
+const DeleteComment = graphql`mutation DeleteCommentMutation($id: ID!) { deleteComment(id: $id) { id } }`
+// Only the author sees the delete button.
```
Server resolver added in the same PR: `deleteComment: (_, { id }) => db.comments.delete(id)`
