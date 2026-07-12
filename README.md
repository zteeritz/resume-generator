# Resume Generator

Generates a one-page PDF resume from a single Python script using
[ReportLab](https://www.reportlab.com/). Editing the resume means editing
plain Python — no Word, no templates, and the layout is reproducible from
version control.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python generate_resume.py
```

This writes `Teerit_Ploensin_Resume.pdf` to the current directory.

To write somewhere else, set the `RESUME_OUTPUT` environment variable:

```bash
RESUME_OUTPUT=build/resume.pdf python generate_resume.py
```

## Editing the resume

All content lives in `generate_resume.py`:

- **Header / summary** — near the top, in the `# ===== HEADER =====` and
  `# ===== SUMMARY =====` blocks.
- **Experience** — each role is a `job(...)` call followed by `bullet(...)`
  lines. `job(role, company, dates, project)` prints the header row; each
  `bullet("...")` adds one bullet point.
- **Skills / certifications / education** — the blocks at the bottom.
- **Styling** — colors are the `DARK` / `ACCENT` / `GREY` constants near the
  top; fonts and spacing are the `ParagraphStyle` definitions below them.

The layout is tuned to fit one page. If you add several bullets and it spills
to a second page, reduce a font size or the `leading` (line spacing) values in
the style definitions, or trim a bullet.

## A note on the generated PDF

`.gitignore` excludes `*.pdf` by default, treating the PDF as a build artifact.
If you'd rather keep the rendered resume in the repo (handy for quickly viewing
it on GitHub), remove the `*.pdf` line from `.gitignore` and commit the file.

## Requirements

- Python 3.8+
- reportlab (see `requirements.txt`)
