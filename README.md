# Weather-Agent 🌦️

A lightweight, terminal-based AI Agent built with the Google GenAI SDK. This agent utilizes Function Calling (Tools) and Chain-of-Thought reasoning to provide real-time weather information while strictly enforcing scope guardrails.

🚀 Features
Native Function Calling: Uses the Gemini 2.5-flash model to intelligently decide when to fetch live weather data.

Chain-of-Thought Logic: Implements a manual loop that processes thoughts, executes tools, and returns responses.

Strict Guardrails: Configured with temperature=0.0 and explicit system instructions to refuse any query unrelated to weather.

Real-Time Data: Integrates with the wttr.in API for accurate, keyless weather lookups.

🛠️ Prerequisites
Python 3.11+

A Google Gemini API Key (Get one here)


![alt text](image.png)