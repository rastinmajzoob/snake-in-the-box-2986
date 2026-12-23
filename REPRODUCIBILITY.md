# What can be repeated, and what cannot

## The result: yes, by everybody, in less than a minute

The claim of this page is: "these two lists are snakes with 2,986 and 1,496 edges". Everybody can check this completely.

- Run `python3 check_path.py` (Python 3, nothing else). It also prints the fingerprint of each path.
  Compare it with the one in `README.md`.
- Or use a program that is not ours, for example the checker on <https://minortriad.com/snake/>.
- Or write your own program from the three rules in `README.md`. The check is exact. It needs no rounding and no random numbers.

`SHA256SUMS.txt` holds the fingerprints of all files of this version.

## The search: not from this page

The search programs, their logs and the collected block paths are not public. So nobody outside the project can repeat the search
or check how the snakes were found. In particular, the sentence "no public path, and nothing made from one, was used as material"
rests on our own records.

What our records say about the search:

| Point | Value |
|---|---|
| Computer | one personal computer; at most 4 threads per search |
| Software | C++17 and Python 3, standard libraries only |
| Entries in our list of runs | 209, together 7,021 seconds: searches, tests, measurements and two corrections |
| Not in this list | small self-tests of our programs, and comparisons of finished paths |
| Later computations that are not in this list, apart from such self-tests and comparisons | two, both on 22 December 2026, about twelve hours after the first publication. The coordinator had not authorized them. One was a search by a helper agent of Claude Opus 5.6 for another question, about all larger dimensions. It used about 20 minutes of computing time before it was stopped. The other was a small comparison program. Claude Opus 5.6 and two helper agents started it four times, for about two and a half minutes in all. It builds paths in 13 dimensions with a very simple rule (up to 1,502 edges, about half as long as our snake there). Nothing from these computations was used for the two snakes, and no path from them is on this page |
| Best run | found the snake with 2,986 edges after 2.2 seconds, but it started from block paths that many earlier runs had collected |
| Last step repeated from its saved block paths, with three seeds | 2,986 edges each time |
| Two shorter repetitions from finished patterns, 13 dimensions | best 2,983 and 2,982 edges; both stood at 2,982 after the last step |
| The same two repetitions, 12 dimensions | 1,494 edges both times, not 1,496 |
| Nine selected pairs of finished patterns, one run of 45 seconds each, 13 dimensions | 2,976 to 2,983 edges |
| 41 short searches from eight selected pairs, up to 33 seconds each, 13 dimensions | 34 ended above 2,972 edges; middle value 2,976, best 2,983. Two stopped at once without a path. Only the search program reported these values. The paths were not saved |
| 11 pairs chosen by a test in 12 dimensions, one test of up to 10 seconds each, 13 dimensions | all passed 2,972 edges, with 2,973 to 2,983 |
| 34 other pairs, one test of up to 10 seconds each, in five runs, 13 dimensions | 11 passed 2,972 edges, best 2,982 |
| Whole process repeated from the empty cube | never |

So a search from one of our best pairs usually passes 2,972 edges, but most of the 34 other pairs did not. 2,986 edges were
reached in one line of runs only.

Known weaknesses:

- The searches stop by the clock and use several threads. So the same start can give a slightly different result.
- Some program versions between the runs were not kept.
- Only 61 of the 209 entries have a path that was saved and verified. Many of the others were not searches for a path.
- The method for choosing between candidate patterns was tested with few repetitions.
- No single step of the method was tested by leaving it out. So we cannot say which steps matter.
- Claude Opus 5.6 did not keep all working rules of the coordinator exactly, for example on memory and on the order of tests. The
  two snakes do not depend on this: they are checked completely after the search.
