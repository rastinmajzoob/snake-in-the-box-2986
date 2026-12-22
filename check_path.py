#!/usr/bin/env python3
"""Checks snakes (induced paths) in the cube. Needs only Python 3.

    python3 check_path.py                   checks the two snakes in this folder
    python3 check_path.py FILE DIMENSION    checks another file with one vertex number per line
"""
import hashlib
import os
import re
import sys

OWN = (("snake_q13_2986", 13), ("snake_q12_1496", 12))      # name of the files, dimension


def first_mistake(path, dimension):
    """Returns a sentence about the first broken rule, or None if the path is a snake."""
    if not path:
        return "the list is empty."
    place = {}                                      # vertex -> its place on the path, counted from 1
    for i, v in enumerate(path, 1):
        if not 0 <= v < 2 ** dimension:
            return "the number %d at place %d is not a vertex of the cube." % (v, i)
        if v in place:
            return "vertex %d is used twice, at places %d and %d." % (v, place[v], i)
        place[v] = i
    for i, v in enumerate(path, 1):
        neighbours = [v ^ (1 << digit) for digit in range(dimension)]   # change one binary digit
        if i < len(path) and path[i] not in neighbours:                 # path[i] is the vertex at place i + 1
            return "the vertices at places %d and %d are not neighbours." % (i, i + 1)
        for w in neighbours:
            if w in place and abs(place[w] - i) != 1:
                return "the vertices at places %d and %d are neighbours, but they do not follow each other." % (i, place[w])
    return None


def fingerprint(path):
    """SHA-256 of the numbers, one per line. For the original file this is also the SHA-256 of the file."""
    return hashlib.sha256("".join("%d\n" % v for v in path).encode("ascii")).hexdigest()


def read_text(name):
    with open(name, encoding="utf-8-sig") as file:
        return file.read()


def read_vertices(name):
    path = []
    for number, line in enumerate(read_text(name).split("\n"), 1):
        word = line.strip()
        if not word:
            continue                                # empty lines are allowed
        if not re.match("^[0-9]{1,20}$", word):
            raise ValueError("line %d is not a vertex number: %r" % (number, word[:40]))
        path.append(int(word))
    return path


def read_steps(name, start):
    """The same path as a line of steps: every character names the binary digit that changes."""
    steps = "".join(read_text(name).split())
    if not re.match("^[0-9a-c]*$", steps):
        raise ValueError("only the characters 0 to 9, a, b and c are allowed.")
    path = [start]
    for step in steps:
        path.append(path[-1] ^ (1 << int(step, 16)))
    return path


def check(vertices_file, dimension, steps_file=None):
    """Prints the answer for one path. Returns 0 (valid), 1 (not valid) or 2 (a file cannot be read)."""
    name = vertices_file
    try:
        path = read_vertices(name)
        mistake = first_mistake(path, dimension)
        print("Fingerprint: %s" % fingerprint(path))
        if steps_file and path:
            name = steps_file
            same = read_steps(name, path[0]) == path
            print("%s describes the same path: %s" % (os.path.basename(name), "yes" if same else "NO"))
            if not same:
                mistake = mistake or "the two files do not agree."
    except (OSError, ValueError) as error:
        reason = getattr(error, "strerror", None) or str(error)
        if isinstance(error, UnicodeDecodeError):
            reason = "this is not plain text. Please save the file again as UTF-8 text."
        message = "CANNOT READ %s: %s" % (os.path.basename(name), reason)
        print(message.encode("ascii", "backslashreplace").decode("ascii"))      # works on every screen
        return 2
    if mistake:
        print("NOT VALID: %s" % mistake)
        return 1
    print("VALID: %d vertices, %d edges, dimension %d" % (len(path), len(path) - 1, dimension))
    return 0


def main():
    words = sys.argv[1:]
    if len(words) == 2 and re.match("^[1-9][0-9]?$", words[1]):
        return check(words[0], int(words[1]))
    if words:
        print("Please type:  python3 check_path.py  or  python3 check_path.py FILE DIMENSION")
        return 2
    folder = os.path.dirname(os.path.abspath(__file__))
    answers = []
    for name, dimension in OWN:
        file = os.path.join(folder, name)
        answers.append(check(file + "_vertices.txt", dimension, file + "_steps.txt"))
        print("")
    return max(answers)


if __name__ == "__main__":
    sys.exit(main())
