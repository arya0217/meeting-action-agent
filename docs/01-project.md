# Project Definition

## Problem

Meeting discussions often contain important tasks, owners,
and deadlines that can be forgotten or manually recorded incorrectly.

## Goal

Build a system that takes a meeting transcript and:

1. Extracts action items
2. Identifies task owners
3. Identifies deadlines
4. Validates the extracted information
5. Creates tasks in Notion
6. Prevents duplicate processing
7. Handles failures gracefully

## Initial Input

A plain text meeting transcript.

## Final Output

Action items created in a Notion database.