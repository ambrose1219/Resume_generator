# ResumeForge
**By Ambrose Wang**

A CLI tool that reads your resume content from plain `.txt` files and uses a local LLM (via Ollama) to automatically generate a polished HTML resume.

---

## 1. Project Logic

The pipeline has 5 stages:

1. **reader.py** — Scans the `sources/` folder and reads all `.txt` files into a dictionary of `{ filename: content }`.

2. **ai_agent.py — Stage 1: Context Labeling** — For each file, the LLM classifies which resume sections it contains (e.g. personal_info, education, work_experience, skills, certifications, projects, achievements). A file can belong to more than one section.

3. **ai_agent.py — Stage 2: Section Generation** — For each resume section, the LLM collects all relevant file contents and extracts structured JSON data for that section.

4. **parser.py** — Parses the raw JSON strings returned by the LLM into Python dataclass objects (defined in model.py), building a complete Resume object.

5. **render.py** — Uses the Jinja2 templating engine to inject the Resume data into `templates/resume_template.html` and writes the final output to `output/resume.html`.

---

## 2. Environment Setup

### Step 1 — Install Ollama
Ollama is a free application that runs LLMs locally on your machine.
Download and install it from: https://ollama.com/download

After installing, make sure the Ollama application is running before executing the program (it runs as a background service).

### Step 2 — Pull a model
```
ollama pull gemma4:e4b
```
Recommended: `gemma4:e4b` (used and tested for this project).

> **Warning:** Models smaller than `gemma4:e4b` may produce incomplete or missing output in some resume sections due to limited instruction-following ability.

### Step 3 — Install Python dependencies
```
pip install ollama jinja2
```

### Step 4 — Set up the folder structure
If the folders were not preserved, recreate them manually in the same directory as `main.py`:

**a)** Create a folder named exactly `templates` and place `resume_template.html` inside it.

**b)** Create a folder named exactly `sources` and place your `.txt` resume content files inside it.
- Only `.txt` files are read — all other file types are ignored
- You can add or delete `.txt` files freely
- Each file can contain any mix of resume content — the program will automatically classify and extract the relevant information

The final structure should look like this:
```
../
├── main.py
├── ai_agent.py
├── reader.py
├── parser.py
├── render.py
├── model.py
├── templates/
│   └── resume_template.html
└── sources/
    └── (your .txt files here)
```

---

## 3. How to Run

From the project root directory, run:
```
python3 main.py <model_name>
```

Example:
```
python3 main.py gemma4:e4b
```

The program will display two progress bars while it runs:
- `Context Labeling` — classifying each source file
- `Generating Resume` — extracting each resume section

When complete, open `output/resume.html` in any browser to view the resume.

---

## Note

This project is a simple concept demonstration of an AI-powered resume generation pipeline. There are many directions it could be extended, for example:

- **Resume structure** — add or remove sections by updating the dataclass in `model.py`, the prompts in `ai_agent.py`, and the template
- **Multiple templates** — add more HTML/CSS themes to `templates/` and let the user select a style before rendering
- **Folder paths** — the source, template, and output folder paths are all configurable in `main.py`
- **Prompt engineering** — the prompts in `ai_agent.py` can be refined for better extraction quality or adapted for different resume styles
- **Output formats** — extend `render.py` to export PDF or DOCX in addition to HTML
- **File type support** — extend `reader.py` to accept other file types such as `.pdf`, `.docx`, or `.md`, not just `.txt`

If you are interested, feel free to download and explore.

---

## Testing Data

Sample source files are included in the `sources/` folder of this repo. You can use them directly to test the program without preparing your own content — just set up the environment and run:

```
python3 main.py gemma4:e4b
```
