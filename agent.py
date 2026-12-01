# Agentic RAG with Pydantic AI and Gemini.
# Based on the Datalumina video "Agentic RAG from scratch in pure Python".
# The agent decides itself which files to list, search and read before answering.

import os
import sys

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")

from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent

import tools

load_dotenv()


class Answer(BaseModel):
    answer: str
    sources: list[str]          # e.g. "groundwater.md lines 20-23"
    confidence: float           # 0 to 1
    found_in_docs: bool


instructions = """You answer questions about water resources using only the markdown files you can access.
First use list_files to see what is there, then search_files to find relevant lines,
then read_file to read the section. Search again with other words if needed.
Give the file names and line numbers you used as sources.
If the files don't contain the answer, say so and set found_in_docs to false."""

agent = Agent(
    os.getenv("MODEL", "google:gemini-2.5-flash"),
    output_type=Answer,
    system_prompt=instructions,
)


@agent.tool_plain
def list_files() -> list[dict]:
    """List the available markdown files with their titles."""
    return tools.list_files()


@agent.tool_plain
def search_files(pattern: str) -> list[dict]:
    """Search all files for a word or regex pattern and return matching lines."""
    return tools.search_files(pattern)


@agent.tool_plain
def read_file(file: str, start: int = 1, end: int | None = None) -> str:
    """Read a file or a range of its lines."""
    return tools.read_file(file, start, end)


def ask(question):
    result = agent.run_sync(question)

    # show which tools the agent called
    for msg in result.all_messages():
        for part in msg.parts:
            if part.part_kind == "tool-call" and part.tool_name != "final_result":
                print(f"  > {part.tool_name}({part.args})")

    a = result.output
    print("\nAnswer:", a.answer)
    print("Sources:", ", ".join(a.sources))
    print("Confidence:", a.confidence, "| found in docs:", a.found_in_docs)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ask(" ".join(sys.argv[1:]))
    else:
        while True:
            q = input("\nQuestion (press Enter to quit): ").strip()
            if not q:
                break
            ask(q)
