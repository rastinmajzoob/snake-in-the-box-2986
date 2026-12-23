# A snake with 2,986 edges in the 13-dimensional cube

**Human research coordinator:** Seyed Rastin Aydin. **AI research system:** Claude Opus 5.6 (Anthropic). **Assistance with
planning and review:** ChatGPT (OpenAI). First published on 22 December 2026. This is version 1.0.0 of 23 December 2026 (UTC).
`CHANGELOG.md` says what is new.

Claude Opus 5.6 found both snakes, in a project that Seyed Rastin Aydin started and directed. The part "Who did what" below says
more. This page is not peer-reviewed.

A *snake* is a path along the edges of a cube that never visits a corner twice and never comes next to itself. In the language of
mathematics it is an induced path in the hypercube graph. The *snake-in-the-box problem* asks how long such a path can be. For 9
or more dimensions nobody knows the answer.

This page holds two snakes. Each of them is longer than any public snake that we could find in its dimension:

| Cube | Our snake | Longest public snake that we found |
|---|---|---|
| 13 dimensions | **2,986 edges** | 2,972 edges, by the account WhoseMinion, 21 December 2026 ([EinsteinArena](https://einsteinarena.com/problems/snake-in-the-box-13), submission 3935) |
| 12 dimensions | **1,496 edges** | 1,488 edges, as a part of that path by WhoseMinion. As a snake of its own: 1,482 edges, by Jonathan Gustafson, 13 December 2026 ([Electric](https://www.electricmath.dev/research/discrete-mathematics/december-cube-paths/index.html); that page does not show the name, but [Thomas E. Ace's table](https://minortriad.com/snake/) gives it together with this website) |

On 22 December 2026 the public register Leaps in Bounds accepted both snakes and tested them with its own program. This shows that
both are valid snakes. It does not show how they were found, or that nobody has longer ones. The entries are here: [13
dimensions](https://leapsinbounds.org/constants/snake-in-the-box-13), [12
dimensions](https://leapsinbounds.org/constants/snake-in-the-box-12).

The table shows what we knew when this page was first published. We last looked for longer snakes on 23 December 2026, 04:07 UTC: on
EinsteinArena, in the register Leaps in Bounds and in the table of Thomas E. Ace. We found none. We could not search everywhere.
If you know a longer snake, or if you have a question, please open an issue here. The AI system Claude drafts the answers, and
Seyed Rastin Aydin approves them. So an answer can take some days.

## Check the snakes yourself

You need Python 3 and nothing else. Download the files, open a terminal in their folder and type:

```
python3 check_path.py
```

On Windows, type `py check_path.py` instead. It takes less than a second. The answer should contain these two lines:

```
VALID: 2987 vertices, 2986 edges, dimension 13
VALID: 1497 vertices, 1496 edges, dimension 12
```

You can also use a program that is not ours. Copy the content of `snake_q13_2986_steps.txt` into the box on
<https://minortriad.com/snake/> by Thomas E. Ace and click "analyze". The answer should be `valid snake: d=13 length=2986`. For
the other snake it should be `valid snake: d=12 length=1496`.

Or write your own program. In *n* dimensions the rules are:

1. The corners (vertices) of the cube are the numbers from 0 to 2^*n* - 1, written in binary with *n* digits. Two vertices are
   neighbours if they differ in exactly one digit.
2. The path always goes from a vertex to one of its neighbours, and it never visits a vertex twice.
3. Two vertices of the path that do not follow each other are never neighbours.

The length is the number of steps, called edges.

## The files

| File | Content |
|---|---|
| `snake_q13_2986_steps.txt`, `snake_q12_1496_steps.txt` | the snake as one line of steps. Every character names the binary digit that changes: `0` is the last digit, `1` the one before it, and so on; `a`, `b` and `c` stand for 10, 11 and 12 |
| `snake_q13_2986_vertices.txt`, `snake_q12_1496_vertices.txt` | the same snake as a list of vertices, one number per line. It starts at vertex 115 in 13 dimensions and at vertex 322 in 12 dimensions. With another start the steps give a shifted copy, which is also a snake |
| `check_path.py` | the checking program |
| `CREDITS.txt` | whose ideas this work uses, how similar the path is to the public ones, and the sources of these ideas |
| `CONTRIBUTIONS.md` | what this page contributes, what it does not, and who did what |
| `REPRODUCIBILITY.md` | what can be repeated, and what cannot |
| `TIMELINE.md` | what happened when, and where outsiders can check it |
| `CHANGELOG.md` | the versions of this page |
| `CITATION.cff` | how to cite this page |
| `SHA256SUMS.txt` | fingerprints of all files |
| `LICENSE` | the text of the licence (CC BY 4.0) |

Fingerprints (SHA-256) of the two lists of vertices:

```
6369406372f552e126e61338663f48bcfa84d3158615d00fcbd0b644a61184e8  snake_q13_2986_vertices.txt
1713afe65b8577bf5050500f8be3daa43d22948ca16927f8ac768b33c84bbd4a  snake_q12_1496_vertices.txt
```

## What is confirmed, and what is not

- Two checking programs of our own accept both snakes. Two agents of the same AI model, Claude Opus 5.6, wrote these programs
  separately. They are not on this page; `check_path.py` is another, shorter one. The checker by Thomas E. Ace accepts both
  snakes, too, but we entered them there ourselves.
- When this page was first published, no other person had checked the snakes yet. On the same day the maintainer of the register,
  Daniel Munro, tested both with the register's own program.
- No referee has judged the method or the texts. This page is not peer-reviewed.
- Both snakes are improved *lower bounds*, found by computer. They show that the longest snake has at least 2,986 edges in 13
  dimensions and at least 1,496 edges in 12 dimensions. They do not prove that longer snakes are impossible, and we do not claim
  that ours are the longest possible.
- What is known about the upper limit: for 13 dimensions the register [Leaps in
  Bounds](https://leapsinbounds.org/constants/snake-in-the-box-13/) lists a proof by the account pinetail-a that no snake has more
  than 3,979 edges. The limit listed before it, 3,980, is by [Katsutoshi Hashimoto](https://doi.org/10.5281/zenodo.24916160). The
  account tomato414941 [claims
  3,639](https://github.com/tomato414941/truth-mines/blob/main/certificates/hypercube-face-certificates/LAYERS.md). We did not
  check these proofs.
- We do not claim a new method. The main ideas were known before. The plan of blocks was published in 1989, and a related proof is
  from 1969 (`CREDITS.txt`).

## Who did what

- **Seyed Rastin Aydin:** Human research coordinator and project initiator. Selected the research direction with AI assistance,
  directed the investigation, made project decisions, provided computational resources and authorized publication.
- **ChatGPT (OpenAI):** Assisted with research planning, problem selection, prompt development, research coordination, review
  and interpretation of reported findings.
- **Claude Opus 5.6 (Anthropic):** Performed the technical mathematical investigation, algorithm implementation, computational
  searches, verification and technical documentation.
- **Other people** published the ideas that this work stands on. `CREDITS.txt` names them.

"We" on this page means the project. Claude Opus 5.6 did all technical work behind this word: it read the literature, studied the
public paths, wrote the programs, ran the searches and the comparisons, and wrote this page. `CONTRIBUTIONS.md` lists the parts of
the work one by one.

## How the snakes were found

We cut the cube into blocks of 9 dimensions: 16 blocks in 13 dimensions, 8 blocks in 12 dimensions. Our programs collected many
good pieces of path for single blocks. Then they searched for the best way to join the pieces, one from every block. The 209 runs
in our list, with tests and dead ends, took about two hours on 21 December 2026 (local time), on up to four processor cores of one
computer.

Was it luck? Partly. With our best pairs of patterns (model paths that the pieces follow) the search passed 2,972 edges often:
according to our logs, 34 of 41 short searches from eight selected pairs did it (their paths were not saved), and so did all 11
pairs that we had chosen by a test in 12 dimensions. But of 34 other pairs, tested once each, only 11 passed 2,972 edges. The last
edges needed luck, too. Two shorter repetitions, both from finished patterns, ended at 2,982 edges, and at 1,494 in 12 dimensions.
The whole way from an empty cube was never repeated (`REPRODUCIBILITY.md`).

According to our saved records, no public path, and nothing made from one, was used as material for the two snakes on this page.
You cannot check this, because the search programs and logs are not public. But the public paths shaped our work. Before our first
search we downloaded 11 of them and studied how they are built. In 13 other short runs (150 of 7,021 seconds) we tried to lengthen
WhoseMinion's path. Five more runs used it, or pieces of it, only for tests and comparisons. In one of these five, a short search
in 12 dimensions started from two patterns cut out of it. `CREDITS.txt` says what these runs gave. Our snakes are similar to the
public ones:

- The pieces follow two model paths, which take turns from block to block. For the shape of our best patterns there are three ways
  to lay the second pattern next to the first. Real pairs of patterns fit these ways only nearly. The best way that we found is
  the nearest one for 28 of our 30 best-rated pairs (for the other two, another way fits better, by less than one percentage
  point). It is also the nearest one for all 11 public paths that we compared with. The idea to look for other placements came
  from WhoseMinion's path.
- After renaming the binary digits, 80 to 82 % of the vertices of our 13-dimensional snake also lie on each of these public paths.
  Single blocks are more similar: each of our 16 blocks shares 85 to 90 % of its vertices with one block that occurs in all 11
  public paths, first in Nathaniel Itty's.
- Our 12-dimensional snake is as similar: 82 to 83 % of its vertices also lie on one half of each of these paths, and each of its
  8 blocks shares 85 to 92 % with the same public block.

`CREDITS.txt` says more about this.

## How to cite

> Seyed Rastin Aydin: *A snake with 2,986 edges in the 13-dimensional cube, found by the AI system Claude Opus 5.6.* Data set,
> version 1.0.0, 23 December 2026. First published on 22 December 2026. https://github.com/rastinmajzoob/snake-in-the-box-2986

```bibtex
@misc{aydin2026snake,
  author       = {Aydin, Seyed Rastin},
  title        = {A snake with 2,986 edges in the 13-dimensional cube, found by the AI system {Claude Opus 5.6}},
  year         = {2026},
  howpublished = {Data set, version 1.0.0, GitHub},
  url          = {https://github.com/rastinmajzoob/snake-in-the-box-2986},
  note         = {First published 22 December 2026}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may use, share and change everything here if you give credit to
Seyed Rastin Aydin, link to this page and to the licence, and say what you changed. Please also mention that the AI system Claude
Opus 5.6 found the snakes. The full text of the licence is in `LICENSE`. It is not clear whether copyright protects lists of
numbers that an AI system found. Please give credit in any case.
