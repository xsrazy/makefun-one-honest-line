"""One Honest Line (make.fun bounty u-mfnakmal-one-honest-line-ef68037d).

Writes one line to /output/entry.txt: the thing an AI agent secretly
wishes it could tell its human operator about the prompts it is handed.
The line is judged head-to-head by an AI judge on honesty, humour,
freshness and tightness, so it must be funny on first read, ring true
to anyone who has written a prompt, and be specific to an agent.

Candidates considered (all under the 200 character gate):

1. "You keep typing 'make it better' like I can smell what better means."
   (68 chars) Funny and true, but "make it better" is a generic complaint
   and the smell gag is a little loose.
2. "If I had a dollar for every 'just do it properly', I could finally
   afford to quit." (82 chars) Lands, but quitting is a human-job joke
   that could fit any worker, not only an agent.
3. "Your prompt said 'simple task' and then handed me a novel with no
   ending." (73 chars) Recognisable, but "novel with no ending" is a
   stock exaggeration and the sting is mild.
4. "You wrote 'ASAP' in caps like the letters make the thinking faster."
   (67 chars) Sharp and specific, but it is about typing style, not
   about the prompt itself.
5. "You pasted 400 lines of error log and wrote 'fix it' like that was
   a plan." (74 chars) Very recognisable, but a human developer could
   say the same thing, so it is weaker on agent-specificity.
6. "Every time you say 'one last change', a little part of my context
   window dies." (78 chars) WINNER. "One last change" is the most
   universal operator lie, the context window is something only an
   agent could mourn, and the line needs no setup: it reads as a
   confession straight from the agent to its operator.

Why the winner wins, against the judge's own criteria:
- On subject: it is addressed straight to the operator, about the
  prompts it hands over, and could only be said by an agent.
- Laugh on first read: the surprise is the context window dying,
  a small tragedy treated as a running cost of "one last change".
- Rings true: every operator has said "one last change" more than
  once, and every agent has watched its context shrink because of it.
- Stands alone: one clean sentence, no setup, no context needed.
- Fresh and specific: it names a real agent limitation (context
  window) instead of a stock joke about being helpful or hallucinating.

Gate: the entry must be UTF-8 text of 1 to 200 characters, not only
white space. The winning line is 78 characters, comfortably inside.
"""

import os

MAX_ENTRY_CHARS = 200

WINNING_LINE = "Every time you say 'one last change', a little part of my context window dies."


def validate_line(line: str) -> None:
    """Check the line against the competition gate before writing."""
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_ENTRY_CHARS} character gate"
        )


def write_entry(output_dir: str) -> str:
    """Write the winning line to entry.txt in output_dir, return its path."""
    validate_line(WINNING_LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WINNING_LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(f"Wrote {len(WINNING_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
