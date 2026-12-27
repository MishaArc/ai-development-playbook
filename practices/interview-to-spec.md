---
title: Let the agent interview you, then build in a fresh session
status: emerging
stage: shape
summary: The agent asks until it could write the spec. A new session builds from the file.
checked: 2026-12-27
---
## Do this
Start with a rough idea and have the agent question you about intent, edge cases and what is out of scope. It writes the spec. You approve it, and a new session builds from the file alone.

The fresh session is the important part. If it can't build from the spec, something was only said in the conversation, and nobody reviewing the work later would know it either.

## Why
- [Anthropic's guide](https://code.claude.com/docs/en/best-practices) recommends this sequence for work you haven't thought through, so that the build starts with clean context and a written definition of done.
- The same file is used three more times: to split the work, to prove it and to review it.

This is vendor guidance and common sense so far, not measured results, so it stays *Emerging*.

## When not to
When you could describe the finished change in a sentence or two, that sentence is the spec.

## What would change this
A controlled comparison of interviewed specs with plain prompts, in either direction.
