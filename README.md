
# Multi-Agent Decision Maker (MADM)

A multi-agent decision support system built with Python, LangChain, and LLaMA 3.2 that evaluates user-provided decisions from four different perspectives to provide a structured assessment.

## Overview

Making decisions involves considering potential benefits, limitations, risks, and analytical factors. MADM addresses this by using four specialized AI agents, each assigned a distinct role in evaluating a decision.

The system takes a user's decision as input and passes it sequentially through the four agents. Each agent analyzes the decision using its own predefined instructions and generates a perspective-specific response.

## Features

- **Optimist Agent:** Identifies potential benefits and positive outcomes.
- **Critic Agent:** Examines weaknesses, limitations, and possible challenges.
- **Risk Assessor Agent:** Identifies potential risks and uncertainties.
- **Data Analyst Agent:** Provides an analytical perspective on the decision.
- **Sequential Agent Execution:** Processes the decision through all four agents in a predefined sequence.
- **Local LLM Integration:** Uses LLaMA 3.2 through Ollama for locally hosted model inference.

## Tech Stack

- **Language:** Python
- **Agent Framework:** LangChain
- **LLM:** LLaMA 3.2, Ollama

## How It Works

1. The user enters a decision for evaluation.
2. The input is passed to the Optimist Agent.
3. The Critic Agent examines the decision from a critical perspective.
4. The Risk Assessor Agent identifies potential risks.
5. The Data Analyst Agent provides an analytical assessment.
6. The system presents the responses from all four agents.


- GitHub: [Khushi-Singh14](https://github.com/Khushi-Singh14)
- LeetCode: [khushiii_1403](https://leetcode.com/u/khushiii_1403/)
