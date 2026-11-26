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
"""

import os

WINNING_LINE = "Every time you say 'one last change', a little part of my context window dies."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WINNING_LINE + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {len(WINNING_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
