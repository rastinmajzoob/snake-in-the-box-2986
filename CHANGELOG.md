# Versions of this page

The two snakes have never changed. Their fingerprints are the same in all versions.

## 1.0.0 (23 December 2026, UTC)

Corrected:

- Who did what (`README.md`, `CREDITS.txt`, `CITATION.cff`): the old text named only Seyed Rastin Aydin and Claude Opus 5.6. It
  did not say that ChatGPT (OpenAI) helped with the planning, the choice of the problem, the prompts, the coordination and the
  review. Now the page names all three and says what each of them did.
- "No public path was used as input" (`README.md`, `CREDITS.txt`): the old text did not say that 13 other runs tried to lengthen
  WhoseMinion's snake, and that five more used it for tests and comparisons. Two of these 18 runs gave paths with 1,491 and 1,494
  edges in 12 dimensions, which we have not published. The sentence itself is more exact now. The page also says now that we
  downloaded and studied 11 public paths before our first search, and that nine of our pairs of patterns contain an exact public
  block. None of these nine was used for a search.
- "All searches together took about two hours" (`README.md`): this is the time of the 209 runs in our list. Apart from small
  self-tests of our programs and comparisons of finished paths, two computations came later: a search by a helper agent of Claude
  Opus 5.6 for another question, and a small comparison program. The coordinator had authorized neither, and nothing from them was
  used for the two snakes (`REPRODUCIBILITY.md`).
- "We" (`README.md`): the old text said that it means Seyed Rastin Aydin and the AI system. Now it says that Claude Opus 5.6 did
  all technical work behind this word. `CREDITS.txt` says the same now.
- How similar our snakes are to the public ones: for common vertices, the old text gave only the number for the whole snake in 13
  dimensions (80 to 82 %). Single blocks are more similar (85 to 90 %). The numbers for 12 dimensions are new, too.
- The plan of blocks is much older than the sources that the old text named. `CREDITS.txt` now names Wojciechowski (1989),
  Christopher A. Taylor (2007) and Evdokimov (2014) for it. It also names Brown (2005) for pools of good snakes from smaller
  cubes, two earlier beam searches for snakes (Meyerson 2015, Allison and Paulusma 2016) and earlier work with stored paths of
  blocks (Balyo, Fieger and Schulz 2017).
- The short citation that GitHub makes from `CITATION.cff` named only Seyed Rastin Aydin. Now the title in this file also names
  the AI system that found the snakes, and the first lines of `README.md` name everybody who contributed.
- Smaller points in `CREDITS.txt`: the snake with 2,972 edges belongs to the same family as the other ten public ones. The name
  "column generation" was not exact for our search. Our records name every step, but some program versions were not kept. The
  credits for Tom Taylor and Ed Wynn are more complete.
- Smaller points in `README.md`: the register's test of both snakes; a more exact sentence about how the two patterns lie next to
  each other (also in `CREDITS.txt`); the names behind the upper bounds; the source for the name Jonathan Gustafson.

New:

- First version with a number, and a list of fingerprints of all files.
- New files: `LICENSE`, `CONTRIBUTIONS.md`, `REPRODUCIBILITY.md`, `TIMELINE.md`, `CHANGELOG.md`, `SHA256SUMS.txt`.
- `LICENSE` holds the official text of CC BY 4.0. The licence is the same as before.
- `CREDITS.txt` tells how WhoseMinion made the snake with 2,972 edges, who else collected and joined pieces of path before us, who
  changed single parts of a path before us, how many of our blocks are mirror images of each other, and why we think that our
  paths are not adaptations of William Toner's path (licence CC BY 4.0).
- `README.md` says how often the search passed 2,972 edges, that both snakes are lower bounds and no proof that longer snakes are
  impossible, that this page is not peer-reviewed, who answers questions, and that it is not clear whether copyright protects such
  lists of numbers. It asks readers to mention Claude Opus 5.6, too, and it has an entry for BibTeX.
- `README.md` and `CITATION.cff` have links to both register entries.

## Without a number (22 December 2026, 20:11 UTC, commit `407096b49781`)

- `README.md` mentions that the register Leaps in Bounds tested and accepted both snakes.

## First publication (22 December 2026, 08:49 UTC, commit `5aca5a4001c6`)

- Both snakes, the checking program, credits and citation.
