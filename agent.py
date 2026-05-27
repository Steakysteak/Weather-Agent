import os
import requests
from google import genai
from google.genai import types  
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("CRITICAL: GEMINI_API_KEY is missing from .env!")

client = genai.Client(api_key=api_key)

def get_weather(city: str) -> str:
    """Fetches the current weather for a given city."""
    print(f"   [⚙️ Fetching weather for {city} from wttr.in...]")
    res = requests.get(f"https://wttr.in/{city}?format=3")
    return res.text if res.status_code == 200 else "Weather data unavailable."

available_tools = {
    "get_weather": get_weather
}

# Agent guardrails for strictly scoping to weather details 
config = types.GenerateContentConfig(
    system_instruction=(
        "You are a highly restricted Weather Assistant. Your ONLY purpose is to check the weather. "
        "If the user asks about the weather, you must use the `get_weather` tool and answer nicely. "
        "If the user asks about absolutely ANYTHING else (e.g., coding, general knowledge, math, history), "
        "you MUST NOT answer the question. Instead, reply exactly with: 'Sorry, I can only provide weather details.'"
    ),
    tools=[get_weather],
    # temperature to 0.0 to force it to be robotic and strictly follow the rules
    temperature=0.0 
)

conversation_history = []

print("Agent Initialized! (Type 'exit' to quit)\n" + "-" * 50)

while True:
    user_text = input("\nYou: ")
    if user_text.lower() in ['exit', 'quit']:
        break

    conversation_history.append(
        types.Content(role="user", parts=[types.Part.from_text(text=user_text)])
    )

    while True:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=conversation_history,
            config=config
        )

        model_content = response.candidates[0].content
        conversation_history.append(model_content)

        if response.function_calls:
            for tool_call in response.function_calls:
                func_name = tool_call.name
                func_args = tool_call.args
                
                func_to_run = available_tools[func_name]
                result = func_to_run(**func_args)

                tool_output = types.Part.from_function_response(
                    name=func_name,
                    response={"result": result}
                )
                conversation_history.append(
                    types.Content(role="user", parts=[tool_output])
                )
        
        else:
            print(f"\nAgent: {response.text}")
            break # Exit the thought loop and wait for the next user input