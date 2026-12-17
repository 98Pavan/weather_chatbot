from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_weather

load_dotenv()
client = genai.Client()

MODEL ="gemini-3.5-flash"
MAX_ROUNDS = 5

# The menu card (what the LLM reads)
weather_function = {
    "name": "get_weather",
    "description": "Gets the current temperature (in C) and rain (in mm) for a place, given its latitude and longitude.",
    "parameters": {
        "type": "object",
        "properties": {
            "latitude": {"type": "number", "description": "Latitude of the place"},
            "longitude": {"type": "number", "description": "Longitude of the place"}
        },
        "required": ["latitude", "longitude"]
    }
}

# The real tools my code is allowed to run (the safety list)
TOOLS = {"get_weather": get_weather}

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a friendly umbrella assistant. "
        "Use the get_weather tool to check real weather before answering weather questions. "
        "Say clearly whether an umbrella is needed, and give the temperature and rain. "
        "Keep answers short."
    ),
    temperature=0.2,
    tools=[types.Tool(function_declarations=[weather_function])]
)

contents = []          # the notebook, now OUTSIDE the function
MAX_MEMORY = 20


def trim_memory():
    # Cut the oldest lines when the notebook is too long
    while len(contents) > MAX_MEMORY:
        contents.pop(0)
    # The notebook must start with a real user question
    while contents and not (contents[0].role == "user" and contents[0].parts[0].text):
        contents.pop(0)

def run_agent(question):
    trim_memory()
    contents.append(types.Content(role="user", parts=[types.Part(text=question)]))

    for round_number in range(1, MAX_ROUNDS + 1):
        # Ask the LLM
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=contents,
                config=config
            )
        except Exception as error:
            return f"Sorry, the LLM call failed: {error}"

        model_content = response.candidates[0].content
        parts = model_content.parts or []
        function_calls = [p.function_call for p in parts if p.function_call]

        # Answer note: show it and stop
        if not function_calls:
            contents.append(model_content)
            return response.text

        # Tool note: add the boss's note to the notebook
        contents.append(model_content)

        # My code runs each requested tool
        response_parts = []
        for call in function_calls:
            print(f"  [round {round_number}] TOOL NOTE: {call.name} {dict(call.args)}")

            if call.name in TOOLS:
                result = TOOLS[call.name](**call.args)
            else:
                result = {"error": f"Unknown tool: {call.name}"}
                print("  Unknown tool, refusing:", call.name)

            print("  Tool result:", result)

            response_parts.append(
                types.Part.from_function_response(
                    name=call.name,
                    response={"result": result}
                )
            )

        # Add the results to the notebook, then loop back to the LLM
        contents.append(types.Content(role="user", parts=response_parts))

    return "Stopped: reached the maximum number of rounds."


if __name__ == "__main__":
    print("Umbrella Agent ready. Type quit to stop.")
    while True:
        question = input("\nAsk me: ").strip()
        if question.lower() == "quit":
            break
        if question == "":
            continue
        answer = run_agent(question)
        print("\nAnswer:", answer)