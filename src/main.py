from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.2")    

def load_transcript():
    with open("meeting.txt", "r") as file:
        transcript = file.read()
    return transcript

def model_input(transcript):
    response = model.invoke(transcript)
    return response.content

def extract_action_items(transcript):
    action_items = [
        {
            "task": "Prepare campaign proposal",
            "owner": "Arya",
            "deadline": "September 1"
        },
        {
            "task": "Create landing page",
            "owner": "Rahul",
            "deadline": None
        },
        {
            "task": "Review campaign results",
            "owner": "Team",
            "deadline": "Next Friday"
        }
    ]

    return action_items

transcript = load_transcript()
response = model_input(transcript)

print(response)
