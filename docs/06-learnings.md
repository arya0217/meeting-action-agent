## Phase 1 — Reading Input

### Learned

- How to open and read a text file
- How `with open()` manages a file
- How to create and call a function
- How `return` passes data back to the caller
- Separation of responsibilities

### Key Concept

A function should perform a focused task and return its result,
rather than deciding what the rest of the program should do with it.

### Built

A `load_transcript()` function that reads `meeting.txt`
and returns its contents.


## Phase 2 — Structured Data

### Learned

- Python lists are ordered collections of values.
- Python dictionaries store data as key-value pairs.
- A list can contain multiple dictionaries.
- Dictionary values can be accessed using keys.
- List items can be accessed using indexes.
- `None` represents the absence of a value.
- `for` loops allow us to process every item in a collection.
- f-strings allow variables and values to be inserted into text.

### Data Structure

Our action items are represented as a list of dictionaries:

```python
[
    {
        "task": "Prepare campaign proposal",
        "owner": "Arya",
        "deadline": "September 1"
    },
    {
        "task": "Create landing page",
        "owner": "Rahul",
        "deadline": None
    }
]
```

## Phase 2.5 — Application Pipeline

### Learned

- Functions can accept data through parameters.
- Arguments are the actual values passed into a function.
- Parameters are the variables that receive those values.
- Functions can transform input data and return output data.
- Different parts of an application can communicate through function inputs and return values.

### Key Concept

The application is beginning to form a pipeline:

Meeting file
→ load_transcript()
→ transcript
→ extract_action_items(transcript)
→ action_items

### Important Insight

The implementation of `extract_action_items()` can change without
necessarily changing the code that calls it.

Currently it returns hardcoded data. Later it will use an LLM to
extract the action items from the transcript.

### Built

Created an `extract_action_items()` function that accepts a transcript
and returns structured action items.


## Phase 3 — First LLM Integration

### Learned

- How to install and run a local LLM using Ollama.
- How LangChain connects Python to Ollama.
- How to create a `ChatOllama` model.
- How `.invoke()` sends input to the model.
- The response from LangChain is an `AIMessage` object.
- `.content` extracts the model's text response.
- Functions can be used to create separate stages in a processing pipeline.

### Pipeline

meeting.txt
→ load_transcript()
→ transcript
→ model_input(transcript)
→ model.invoke()
→ AIMessage
→ response.content

### Key Concept

The LLM currently produces free-form text. Our application needs
structured data that Python can reliably process.

### Built

Connected the meeting transcript to a local Llama 3.2 model through
LangChain and Ollama.

### Current Problem

The LLM understands the meeting, but its output format is not
guaranteed. The next phase will make the output structured and
validated.