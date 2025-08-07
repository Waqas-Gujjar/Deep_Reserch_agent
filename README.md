```markdown
# DeepResearchAgent

DeepResearchAgent is an AI-powered agent designed to perform deep research by leveraging reliable web data sources. It integrates APIs like Tavily and Gemini (via OpenAI SDK) to provide comprehensive and well-analyzed responses to your queries.

---

## Features

- Interactive command-line agent that accepts user queries.
- Real-time streaming response with a "thinking..." spinner.
- Utilizes Tavily API for advanced web search.
- Integrates Gemini OpenAI model for natural language reasoning.
- Modular tool-based architecture for flexible research capabilities.

---

## Requirements

- Python 3.10 or higher
- A `.env` file containing the following environment variables:
  - `GEMINI_API_KEY`
  - `GRMIN_BASE_URL`
  - `TAVILY_API_KEY`
- Required Python packages (see `requirements.txt`):

```

requests
python-decouple
agents
openai
asyncio
dataclasses

````

---

## Setup

1. Clone the repository:

```bash
git clone https://github.com/yourusername/DeepResearchAgent.git
cd DeepResearchAgent
````

2. Create a `.env` file and add your API keys:

```
GEMINI_API_KEY=your_gemini_api_key
GRMIN_BASE_URL=your_gemini_base_url
TAVILY_API_KEY=your_tavily_api_key
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the agent:

```bash
python main.py
```

Then type your query in the CLI.
The agent will stream the answer in real-time.
Type `exit` or `quit` to stop the program.

---

## Code Overview

* `deep_research_tool`: Queries the Tavily API to retrieve relevant research data.
* `special_prompt`: Provides the agent with instructions on how to respond.
* `thinking_spinner`: Displays a CLI "thinking..." animation while waiting for a response.
* `interactive_loop`: Continuously accepts user input until exit command.

---

## License

MIT License

---

## Author

Waqas Younas Gujar
Email: [wg4941792@gmail.com](mailto:your.email@example.com)


---

## Notes

* Ensure your API keys are valid and have access permissions.
* This project is intended for learning and research purposes.
* Contributions and feedback are welcome!

```

---

If you want, I can also provide a `requirements.txt` file or any other docs. Just ask!
```
