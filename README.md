# Agentic RAG with Gemini

This is the second RAG implementation for my Generative AI assignment. It follows the Datalumina video on building agentic RAG in plain Python with Pydantic AI.

In the first project the program always does one similarity search and passes the results to the model. Here the model is given three tools and works out for itself how to find the answer:

- `list_files` shows which documents exist,
- `search_files` searches every file for a word or regex, like grep,
- `read_file` returns a range of lines with line numbers.

The agent usually lists the files, searches for a few keywords, reads the most promising section and then answers. If a search finds nothing it tries other words. There is no vector database; the documents are plain markdown files in the `docs` folder (short notes I wrote on groundwater, irrigation, hydrological modelling, floods, IWRM, karez systems and water quality).

The answer comes back as a Pydantic object with the answer, the files and lines used, a confidence value and a flag saying whether the answer was found in the documents. Pydantic AI checks the output against this model and asks Gemini to try again if it doesn't match.

## Setup

You need Python 3.10 or newer and a Gemini API key from https://aistudio.google.com/apikey.

```
git clone https://github.com/Abdullah0915/agentic-rag-gemini.git
cd agentic-rag-gemini
python -m venv venv
venv\Scripts\activate          (on Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and put your key in it.

## Running

Ask one question:

```
python agent.py "What is the WHO limit for arsenic in drinking water?"
```

or run `python agent.py` and type questions one after another. The tool calls the agent makes are printed before the answer, so you can follow what it did.

Some questions to try:

- Why have many karez systems in Balochistan dried up?
- Compare surface, sprinkler and drip irrigation efficiency.
- Which metrics are used to calibrate a hydrological model?
- Who won the 2022 World Cup? (not in the documents, so it should say it doesn't know)

To use your own documents, put `.md` files in the `docs` folder. Nothing needs to be re-indexed.

## Files

- `agent.py`: the agent, its instructions and the output model
- `tools.py`: the three file tools
- `docs/`: the document collection
- `requirements.txt`: pydantic-ai-slim with the Google extra, and python-dotenv
