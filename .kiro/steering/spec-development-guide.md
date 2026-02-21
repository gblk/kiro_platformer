---
inclusion: auto
fileMatchPattern: '**/specs/**/*'
---

# Spec-Based Development Guide

This guide provides best practices for working with specs in this project.

## Spec Structure

Each spec lives in `.kiro/specs/{feature-name}/` with three core files:
- `requirements.md` - What we're building and why
- `design.md` - How we'll build it, including correctness properties
- `tasks.md` - Step-by-step implementation checklist

## Requirements Best Practices

- Write clear user stories with "As a... I want... So that..." format
- Define measurable acceptance criteria for each requirement
- Keep requirements focused on WHAT, not HOW
- Number requirements for easy reference (1.1, 1.2, etc.)

## Design Best Practices

- Reference requirements explicitly (e.g., "Satisfies Requirement 1.2")
- Define correctness properties that can be tested
- Include both unit test examples and property-based test properties
- Document key architectural decisions
- Keep designs implementation-agnostic where possible

## Task Execution Best Practices

- Execute tasks sequentially, one at a time
- Always read requirements.md and design.md before implementing
- Write tests BEFORE or ALONGSIDE implementation code
- Update task status as you progress
- Stop after each task for review - don't auto-continue

## Property-Based Testing

- Properties express universal truths about your code
- Use PBT to validate correctness across many inputs
- Complement unit tests (specific examples) with property tests (general rules)
- When a property fails, triage: is it a bug, bad test, or unclear spec?

## Iterative Refinement

- Specs are living documents - update them as you learn
- If implementation reveals spec issues, pause and refine the spec
- Always sync user on spec changes before continuing implementation
