# Novel Task Example

## Task

- Character arc analysis for `林澈`

## Input

- `book_id`: `book_001`
- `character_name`: `林澈`

## Retrieval Plan

- retrieve chapter summaries first
- use event timeline if available
- fetch original passages for turning points

## Evidence Rules

- every turning point must include at least one citation
- if evidence is insufficient, set `abstained=true`

## Output

- initial state
- turning points
- final state
- confidence
- citations

## Minimum Eval

- citation present
- turning point detected
- no unsupported claims
