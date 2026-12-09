# Brief: Phase 4 container search (Stage 1B)

Working folder: `C:\Users\hp\Pictures\mains`.

## The goal
For your group of questions, find **ONE container**: a single source that **contains** the answer to as many of them as possible. It can be a book, a report, a compilation or a question collection.
- Prefer free and official sources, then free coaching PDFs.
- A paid book may be listed, but label its coverage `expected, unverified` unless you can read its text.

## Inputs
- Question text, options and answer: `research/stage-1b/_work/wb-P1-A.md`, `wb-P1-B.md` and `wb-P2-A.md`. Search for the question ID.
- ACF (answer-critical facts) and notes: `research/stage-1b/_work/cov-*.py`. Each question has an `acf` list.

## Grades (judged against the ACF)
| Grade | Meaning |
|---|---|
| C1 | The container has the question or its exact statement set |
| C2 | It has all the ACF |
| C3 | Partial |

**Verify by reading the container text**, using fetch_content or firecrawl_scrape (load them with ToolSearch). A search snippet is never enough. Each C1 or C2 needs a location (URL plus section or page) and a verbatim snippet of 25 words or fewer.

## Method
1. List 3-5 candidate containers. Use web search: tinyfish `search`, or `firecrawl_search`.
2. Test the top 2-3 against **all** questions in the group.
3. Pick the best one; optionally also a runner-up.
4. If the container is a free PDF, you may download it to `research/_library/<publisher>/<title>/<year>/english/all/` and convert it to `.md`, with a `## PDF page N` line per page via pymupdf.
   - Run Python with `-I`.
   - Use curl `-A "Mozilla/5.0" -L`.
5. Don't bypass CAPTCHAs.

## Output
Write ONLY these two files and append as you go.

**1. `research/stage-1b/_work/cov-extra-<group>.py`**
```python
CONT = {"WEB-visionias-ca-2026-03": dict(title="Vision IAS Monthly Current Affairs, March 2026 (English)", url="https://...", pages=120, est=False, access="free PDF")}
ADD = {}
ADD["P2-Q020"] = [dict(unit="WEB-visionias-ca-2026-03", g="C2", loc="URL · section 'Exercise ...' · p.45", snip="...")]
```
- If you downloaded a file, use `unit="LIB-<filename>"` and set `path` in CONT.
- `pages` is the real page count, or an honest printed-page estimate with `est=True`.

**2. `research/stage-1b/_work/containers-<group>.md`**
- the group's questions
- the candidates tried, with per-question grades
- the chosen container and why
- the access route
- the questions still uncovered, with one line each on why

Check that the Python is valid at the end.

## Final message
Short: the chosen container, how many questions it covers at C1/C2 out of the group, and the questions still uncovered.
