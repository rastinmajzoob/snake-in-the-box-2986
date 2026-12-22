# A snake with 2,986 edges in the 13-dimensional cube

By **Seyed Rastin Aydin**, with the AI system Claude Opus 5.6 (Anthropic). Published on 22 December 2026.

A *snake* is a path along the edges of a cube that never visits a corner twice and never comes next to itself. In the language of
mathematics it is an induced path in the hypercube graph. The *snake-in-the-box problem* asks how long such a path can be. For 9 or
more dimensions nobody knows the answer.

This page holds two snakes. Each of them is longer than any public snake that we could find in its dimension:

| Cube | Our snake | Longest public snake that we found |
|---|---|---|
| 13 dimensions | **2,986 edges** | 2,972 edges, by the account WhoseMinion, 21 December 2026 ([EinsteinArena](https://einsteinarena.com/problems/snake-in-the-box-13), submission 3935) |
| 12 dimensions | **1,496 edges** | 1,488 edges, as a part of that path by WhoseMinion. As a snake of its own: 1,482 edges, by Jonathan Gustafson, 13 December 2026 ([Electric](https://www.electricmath.dev/research/discrete-mathematics/december-cube-paths/index.html)) |

On 22 December 2026 the public register [Leaps in Bounds](https://leapsinbounds.org/constants/snake-in-the-box-13/) tested both snakes with
its own program and accepted them.

We last read EinsteinArena on 22 December 2026 at 08:47 UTC. We could not search everywhere. If you know a longer snake, please open an issue here.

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
<https://minortriad.com/snake/> by Thomas E. Ace and click "analyze". The answer should be `valid snake: d=13 length=2986`. For the other
snake it should be `valid snake: d=12 length=1496`.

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
| `CITATION.cff` | how to cite this page |

Fingerprints (SHA-256) of the two lists of vertices:

```
6369406372f552e126e61338663f48bcfa84d3158615d00fcbd0b644a61184e8  snake_q13_2986_vertices.txt
1713afe65b8577bf5050500f8be3daa43d22948ca16927f8ac768b33c84bbd4a  snake_q12_1496_vertices.txt
```

## What is confirmed, and what is not

- Two checking programs of our own accept both snakes. Two agents of the same AI model wrote these programs separately. They are not on
  this page; `check_path.py` is another, shorter one. The checker by Thomas E. Ace accepts both snakes, too, but we entered them there
  ourselves.
- When this page was published, no other person had checked the snakes yet.
- We do not claim that they are the longest possible. For 13 dimensions the register
  [Leaps in Bounds](https://leapsinbounds.org/constants/snake-in-the-box-13/) lists a proof that no snake has more than 3,979 edges.
  Another project [claims 3,639](https://github.com/tomato414941/truth-mines/blob/main/certificates/hypercube-face-certificates/LAYERS.md).
  We did not check these proofs.
- We do not claim a new method. This way of building long snakes was known before.

## Who did what

- **Seyed Rastin Aydin**, the human research coordinator, chose the problem, set the goals, the limits and the rules for honest reporting,
  decided to continue after the first results and to publish them, and provided the computer.
- **Claude Opus 5.6**, an AI system by Anthropic, worked out the methods, wrote all programs and texts, including this page, and ran
  all searches.
- **Other people** published the ideas that this work stands on. `CREDITS.txt` names them.

"We" on this page means Seyed Rastin Aydin and the AI system.

## How the snakes were found

We cut the cube into blocks of 9 dimensions: 16 blocks in 13 dimensions, 8 blocks in 12 dimensions. Our programs collected many good
pieces of path for single blocks. Then they searched for the best way to join the pieces, one from every block. All searches together
took about two hours on 21 December 2026 (local time), on up to four processor cores of one computer.

According to our saved records, no public path was used as input. The search programs and logs are not part of this page, so you cannot
check this here. But we studied the public paths, and our snakes are similar to them:

- The pieces follow two model paths, which take turns from block to block. These two lie next to each other in the same way as in all 11
  public paths that we compared with. The idea to look for other placements came from WhoseMinion's path, and the best one that our
  programs found is this one.
- After renaming the binary digits, 80 to 82 % of the vertices of our 13-dimensional snake also lie on each of these public paths.

`CREDITS.txt` says more about this.

## How to cite

> Seyed Rastin Aydin: *A snake with 2,986 edges in the 13-dimensional cube.* 22 December 2026. Found with the AI system Claude Opus 5.6
> (Anthropic). https://github.com/rastinmajzoob/snake-in-the-box-2986

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may use, share and change everything here if you give credit to Seyed
Rastin Aydin, link to this page and to the licence, and say what you changed.
