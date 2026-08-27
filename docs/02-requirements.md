## Functional Requirements

- FR-01
The system must accept a meeting transcript.

- FR-02
The system must extract action items.

- FR-03
Every action item must contain a task description.

- FR-04
The system should identify an owner when one exists.

- FR-05
The system should identify a deadline when one exists.

- FR-06
The system must create extracted tasks in Notion.

- FR-07
The system must not process the same meeting twice.

## Non-Functional Requirements

- NFR-01
The system should handle invalid LLM output gracefully.

- NFR-02
External API failures must not crash the entire application.

- NFR-03
API credentials must not be hardcoded.

- NFR-04
Important operations should be logged.