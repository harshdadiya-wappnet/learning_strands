from strands_tools.browser.local_chromium_browser import LocalChromiumBrowser
from strands_tools import calculator, file_read, shell

from strands.agent import Agent
from strands.models.openai import OpenAIModel
# from strands.models.gemini import GeminiModel

import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

AUTOMATION_PROFILE_DIR = os.path.expanduser("~/.cache/jarvis-chromium-profile")
os.makedirs(AUTOMATION_PROFILE_DIR, exist_ok=True)

SYSTEM_INSTRUCTIONS = f"""
You are a helpful AI assistant named Jarvis and today is {datetime.now().strftime("%Y-%m-%d")} and time is: {datetime.now().strftime("%H:%M:%S")}, 
When using the browser tool:

1. If no session exists, first call:
   action: init_session
   session_name: jarvis-browser

2. Then perform browser actions such as:
   - navigate
   - click
   - type
   - screenshot

Always reuse the same session_name: jarvis-browser.
"""


browser = LocalChromiumBrowser(
    launch_options={
        "persistent_context": True,
        "user_data_dir": AUTOMATION_PROFILE_DIR,
        "headless": False
    }
)

browser_tool = browser.browser

# gemini_model = GeminiModel(
#     client_args={
#         "api_key" : os.getenv("GEMINI_API_KEY")
#     },
#     model_id="gemini-2.5-flash"
# )

openai_model = OpenAIModel(
    client_args={
        "api_key" : os.getenv("OPENAI_API_KEY")
    },
    model_id="gpt-4.1"
)

my_agent =  Agent(
    model=openai_model,
    name="Helpfull Assistant",
    system_prompt=SYSTEM_INSTRUCTIONS,
    tools=[calculator, file_read, shell, browser_tool]
)


while True:
    try:
        user_message = input("\nYou: ").strip()
        if not user_message:
            continue
        if user_message.lower() in ("exit", "quit", "q"):
            print("Exiting.")
            break

        response_obj = my_agent(user_message)

        # Check if message exists and has content
        if response_obj.message and "content" in response_obj.message:
            response_texts = response_obj.message["content"]
        else:
            print("AI: (No response received)")
            continue  # Skip to next iteration if no content

        # Extract text content from content blocks
        output_text = []
        for content_block in response_texts:
            if "text" in content_block:
                output_text.append(content_block["text"])
            elif "toolResult" in content_block:
                # Handle tool results
                tool_content = content_block["toolResult"].get("content", [])
                for block in tool_content:
                    if "text" in block:
                        output_text.append(block["text"])

        final_output = "".join(output_text).strip()
        # print(f"AI: {final_output}")

    except KeyboardInterrupt:
        print("\nExiting.")
        break
