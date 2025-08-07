import asyncio
import requests
from dataclasses import dataclass
from agents import (
    Agent,
    Runner,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    function_tool,
    set_tracing_disabled,
    RunContextWrapper
)
from decouple import config
from openai.types.responses import ResponseTextDeltaEvent


# ✅ Load from .env
GEMINI_API_KEY = config("GEMINI_API_KEY")
GEMINI_BASE_URL = config("GRMIN_BASE_URL")
TAVILY_API_KEY = config("TAVILY_API_KEY")


set_tracing_disabled(disabled=True)

# ✅ Define user context
@dataclass
class Usercontext:
    username: str
    email: str | None = None


# ✅ Define the function tool
@function_tool
def deep_research_tool(topic: str) -> str:
    print(f"\n🛠 [TOOL] Running Tavily search for topic: {topic}")
    
    tavily_url = "https://api.tavily.com/search"
    headers = {"Authorization": f"Bearer {TAVILY_API_KEY}"}
    data = {
        "query": topic,
        "search_depth": "advanced",
        "include_answer": True,
        "include_raw_content": False
    }

    try:
        response = requests.post(tavily_url, json=data, headers=headers)
        response.raise_for_status()
        search_data = response.json()
        print("✅ [TOOL] Tavily data received.")
    except Exception as e:
        print("❌ [TOOL ERROR]:", str(e))
        return f"❌ Tavily error: {str(e)}"

    results = search_data.get("results", [])
    if not results:
        print("⚠️ [TOOL] No results found.")
        return "⚠️ No search results found."

    knowledge_context = "\n".join(
        [f"{i+1}. {r['title']}: {r['content']}" for i, r in enumerate(results[:5])]
    )

    response_intro = (
        f"🔎 [TOOL OUTPUT] Here's a deep and thoughtful analysis on **{topic}** based on reliable web data:\n\n"
    )
    response_content = (
        f"{knowledge_context}\n\n"
        "🧠 [LLM] Based on the above information, here's a well-thought-out synthesis:\n"
        f"(Let Gemini model complete the reasoning here.)"
    )

    return response_intro + response_content


# ✅ Prompt generation logic
def special_prompt(special_context: RunContextWrapper[Usercontext], agent: Agent[Usercontext]) -> str:
    return (
        f"You are DeepResearchAgent, a research-focused AI created by Waqas. "
        f"Your goal is to search deeply and synthesize useful information from the web. "
        f"User: {special_context.context.username}, Agent: {agent.name}. "
        f"When asked 'What is your name?', reply with: 'I am DeepResearchAgent, built to assist with knowledge discovery.'"
    )


# ✅ Set up Gemini client and model
external_clients = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=GEMINI_BASE_URL)
model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_clients)


# ✅ Create the agent
agent = Agent(
    name="Deep_Research_agent",
    model=model,
    instructions=special_prompt,
    tools=[deep_research_tool],
)


async def thinking_spinner(stop_event):
    spinner = ['|', '/', '-', '\\']
    idx = 0
    while not stop_event.is_set():
        print(f"\r🤖 Thinking... {spinner[idx % len(spinner)]}", end='', flush=True)
        idx += 1
        await asyncio.sleep(0.2)
    print("\r", end='')  # Clear the line


async def interactive_loop():
    user_context = Usercontext(username="abdullah")

    while True:
        user_input = input("\n🗨️ You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("👋 Exiting DeepResearchAgent. Goodbye!")
            break

        stop_spinner = asyncio.Event()
        spinner_task = asyncio.create_task(thinking_spinner(stop_spinner))

        output = Runner.run_streamed(
            starting_agent=agent,
            input=user_input,
            context=user_context
        )

        first_event_received = False

        async for event in output.stream_events():
            if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                if not first_event_received:
                    stop_spinner.set()
                    await asyncio.sleep(0.1)
                    print("\n")  # new line after spinner stops
                    first_event_received = True

                print(event.data.delta, end="", flush=True)

        await spinner_task


async def main():
    print("🤖 Welcome to DeepResearchAgent! Type your query or 'exit' to quit.")
    await interactive_loop()


if __name__ == "__main__":
    asyncio.run(main())
