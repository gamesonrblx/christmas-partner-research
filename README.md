# Will You Bring a Girl Home This Christmas?

*Family Visits, Invitation Timing, and Regional Parity* · Preprint v1 · 13 December 2026

**[Read the seven-page paper (PDF)](Christmas-preprint.pdf)** · [LaTeX source](Christmas-preprint.tex) · [Python analysis](analysis.py)

A family asking whether to set another place may be asking two questions. How many people are coming to dinner? And how serious is this relationship?

This study uses four published surveys to distinguish bringing a partner home for the first time, spending Christmas Day with a partner’s family, and celebrating at their house.

## Findings

- **17%** of partnered respondents in a [2025 US survey](https://tawkify.com/blog/dating/holiday-dating-timeline-survey) planned a first holiday homecoming with a partner. The survey included 1,000 people overall. The size of the partnered subgroup was not published.
- **Six months** was the median preferred wait before inviting a partner to a holiday gathering. [The original chart](https://tawkify.kinsta.cloud/wp-content/uploads/2025/12/couple-dating-scaled.webp) shows that 39% chose exactly six months. Including longer waits brings the share to 57%.
- **Six percentage points** separated the highest and lowest regional shares planning Christmas Day contact with a partner’s family in [Great Britain in 2010](https://ygo-assets-websites-editorial-emea.yougov.net/documents/YG-YouGov-Life-Christmas-Day_6_Family_4mOMvyY.pdf). The age-group range was eighteen points.

The paper also compares [seven European markets](https://cdn.yougov.com/cumulus_uploads/document/u9prscml0t/November_Eurotrack_Xmas_Website.pdf) and uses [UK and US panel data](https://static1.squarespace.com/static/5436c7bae4b0193dcc7fd95e/t/5c1a294370a6ad997f98113e/1545218375034/Christmas%2Bsnapshot.pdf) to quantify how much the answers about company and venue can differ.

## Reproduce the results

Run from the repository root with Python 3.9 or later. The script includes the published aggregate inputs and uses only the standard library.

```sh
python analysis.py
```

To typeset the manuscript with [Tectonic](https://tectonic-typesetting.github.io/), run the following command. The first build may download LaTeX packages. All figures and references are in the source file.

```sh
tectonic Christmas-preprint.tex
```

The manuscript tables are transcribed in LaTeX. Changes to the Python inputs do not automatically update the PDF.

## Scope and disclosure

This independent preprint has not undergone peer review. It uses published aggregates and contains no simulated participants or private survey records. OpenAI Codex assisted with research, writing, code and typesetting. The title is playful. The surveys cover partners of any gender and cannot predict any individual’s Christmas plans.
