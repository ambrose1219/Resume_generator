# ResumeForge

A CLI tool that reads your resume content from plain `.txt` files and uses a local LLM (via Ollama) to automatically generate a polished HTML resume.

## Requirements

- [Ollama](https://ollama.com/download) installed and running
- Python 3
- `pip install ollama jinja2`

## How to Run

```
python3 main.py <ollama_model_name>
```

The output is saved to `output/resume.html` — open it in any browser.

## Project Structure

```
Final_project/
|-- main.py                  Entry point — run this file
|-- ai_agent.py              LLM prompts and two-stage pipeline
|-- reader.py                Reads .txt files from sources/
|-- parser.py                Parses LLM JSON output into Python objects
|-- render.py                Renders HTML using Jinja2
|-- model.py                 Dataclass definitions for resume sections
|-- sources/                 Put your .txt resume content files here
|   |-- ..                   All the source files
|-- templates/               HTML template (do not rename or move)
|   |-- resume_template.html
```

See `README.txt` for full setup instructions.
