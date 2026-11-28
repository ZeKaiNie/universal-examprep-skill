# -*- coding: utf-8 -*-
"""Problem-first teaching units: duplicates merged, lecture text taught inside the first problem
that needs it, formula-sheet starting points, variants, mistake causes and coverage."""
from tests import skillpath  # noqa: F401  (skill folder on sys.path)
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest

from coach import cli
from coach import questions as qmod
from coach import units as um

LECTURE = """# Lecture 1: Electrostatics

## Gauss's law

Gauss's law says the electric flux through a closed surface equals the enclosed charge divided by epsilon0.
For a sphere of charge, choose a spherical Gaussian surface; by symmetry E is radial and constant on it.

## Line charge

For an infinite line charge with density lambda, a coaxial cylinder of radius r and length h gives
E times 2 pi r h equals lambda h over epsilon0, so the field falls off as one over r.

## Dielectric history

Faraday kept a laboratory diary for forty years and wrote letters to many colleagues about it.
"""

HOMEWORK = """Problem 1. A solid sphere of radius R carries uniform charge density rho. Use a spherical Gaussian surface to find the electric field inside the sphere.

Problem 2. An infinite line charge has density lambda. Use a coaxial cylinder of radius r and length h to find the electric field at distance r.
"""

SOLUTIONS = """Problem 1 Solution
Gauss's law with a spherical Gaussian surface of radius r < R: E 4 pi r^2 = rho (4/3) pi r^3 / epsilon0, so E = rho r / (3 epsilon0).

Problem 2 Solution
Coaxial cylinder: E 2 pi r h = lambda h / epsilon0, so E = lambda / (2 pi epsilon0 r).
"""

PRACTICE = """Problem 1. An infinite line charge has density lambda. Use a coaxial cylinder of radius r and length h to find the electric field at distance r.
Answer: E = lambda / (2 pi epsilon0 r)

Problem 2. A hollow sphere with inner radius a and outer radius b carries charge density rho between a and b. Find the field for a < r < b.
Answer: E = rho (r^3 - a^3) / (3 epsilon0 r^2)
"""

FORMULAS = """Formula sheet
Gauss's law: closed integral of E dot dA = Q_enc / epsilon0
Charge from density: Q = integral of rho dV
Potential: V = - integral of E dot dl
"""


class UnitLogicTest(unittest.TestCase):
    def test_duplicates_merge_and_keep_every_source(self):
        a = {"question": "An infinite line charge has density lambda. Find the electric field at distance r.",
             "answer": None, "answer_source": None, "source": {"file": "hw1.md", "page": 1, "kind": "homework"}}
        b = {"question": "An infinite line charge has density λ. Find the electric field at distance r .",
             "answer": "E = λ/(2π ε0 r)", "answer_source": {"file": "quiz.md", "page": 2}, "source": {"file": "quiz.md", "page": 2, "kind": "exam"}}
        c = {"question": "A ring of radius a carries charge Q. Find the field on its axis.", "answer": None,
             "answer_source": None, "source": {"file": "hw1.md", "page": 1, "kind": "homework"}}
        out = qmod.merge_duplicates([a, b, c])
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["also"], [b["source"]])
        self.assertEqual(out[0]["answer"], "E = λ/(2π ε0 r)")  # the missing answer comes from the copy
        self.assertTrue(out[0]["also_exam"])
        self.assertEqual(out[1]["also"], [])

    def test_lecture_piece_goes_to_the_first_problem_that_needs_it(self):
        sphere = {"id": "q1", "question": "Solid sphere, uniform rho: use a spherical Gaussian surface to find E inside.",
                  "options": [], "answer": "E 4 pi r^2 = rho (4/3) pi r^3 / epsilon0"}
        line = {"id": "q2", "question": "Infinite line charge lambda: use a coaxial cylinder of radius r and length h to find E.",
                "options": [], "answer": "E 2 pi r h = lambda h / epsilon0"}
        pieces = [("lec1.md", 1, i, txt) for i, txt in enumerate(LECTURE.split("\n\n## ")[1:])]
        assign, unused = um.assign_pieces([sphere, line], pieces)
        self.assertEqual(assign["q1"], [0])   # Gauss's law + sphere
        self.assertEqual(assign["q2"], [1])   # line charge
        self.assertEqual(unused, [2])         # the history paragraph is used by no problem

    def test_starting_formulas(self):
        formulas = [{"file": "formula_sheet.md", "page": 1, "text": l} for l in FORMULAS.split("\n")[1:]]
        q = {"question": "Use Gauss's law to find the enclosed charge Q_enc and the field E.", "options": [], "answer": None}
        self.assertIn("Gauss's law", um.starting_formulas(q, formulas, k=1)[0]["text"])


class UnitCliTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="ecc-")
        self.mat = os.path.join(self.dir, "course")
        os.makedirs(self.mat)
        for name, text in (("lec1_electrostatics.md", LECTURE), ("hw1.md", HOMEWORK), ("hw1_solutions.md", SOLUTIONS),
                           ("practice_quiz1.md", PRACTICE), ("formula_sheet.md", FORMULAS)):
            with open(os.path.join(self.mat, name), "w", encoding="utf-8") as fh:
                fh.write(text)
        self.ws = os.path.join(self.mat, "exam-cram")
        os.environ["EXAM_CRAM_WORKSPACE"] = self.ws
        self._pointer = cli.POINTER
        cli.POINTER = os.path.join(self.dir, "home", "last_workspace")

    def tearDown(self):
        cli.POINTER = self._pointer
        os.environ.pop("EXAM_CRAM_WORKSPACE", None)
        shutil.rmtree(self.dir, ignore_errors=True)

    def run_cli(self, *argv):
        del cli._SHOWN[:]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cli.main(list(argv))
        return rc, buf.getvalue()

    def state(self):
        with open(os.path.join(self.ws, "study_state.json"), encoding="utf-8") as fh:
            return json.load(fh)

    def bank(self):
        with open(os.path.join(self.ws, "quiz_bank.json"), encoding="utf-8") as fh:
            return {q["id"]: q for q in json.load(fh)}

    def test_problem_first_session(self):
        rc, out = self.run_cli("setup", self.mat, "--days", "5")
        self.assertIn("1 duplicate(s) merged", out)
        self.assertIn("Teaching units: 2 problems", out)
        self.assertIn("Formula sheet: 3 formula lines", out)
        bank = self.bank()
        self.assertEqual(len(bank), 3)  # the line-charge problem appears in the homework and the practice quiz
        line = next(q for q in bank.values() if "line charge" in q["question"])
        self.assertEqual([s["file"] for s in line["also"]], ["practice_quiz1.md"])

        # step 1: the sphere problem, with the Gauss's-law text, a formula-sheet start and the solution
        rc, out = self.run_cli("next")
        self.assertIn("step 1/3 · problem q001", out)
        self.assertIn("solid sphere", out.lower())
        self.assertIn("Gaussian surface", out)
        self.assertIn("Possible starting formulas", out)
        self.assertIn("closed integral of E dot dA", out)
        self.assertIn("rho r / (3 epsilon0)", out)
        self.assertNotIn("Faraday", out)
        self.assertIn("python coach.py variant q001", out.splitlines()[-1])

        # step 2: the line charge, which a past exam also asked
        rc, out = self.run_cli("next")
        self.assertIn("problem q002", out)
        self.assertIn("also appears in: practice_quiz1.md p.1 (a past exam asked it)", out)
        self.assertIn("coaxial cylinder", out)

        # step 3: the lecture text no problem uses
        rc, out = self.run_cli("next")
        self.assertIn("lecture text no problem uses", out)
        self.assertIn("Faraday", out)
        self.assertIn("python coach.py quiz", out.splitlines()[-1])

        rc, out = self.run_cli("status")
        self.assertIn("Covered: problems 2/2 · lecture pieces", out)

        # the past-exam problem that was not taught is what the quiz asks
        rc, out = self.run_cli("quiz", "-n", "1")
        self.assertIn("hollow sphere", out)

    def test_variants_mistake_causes_and_cheat_sheet(self):
        self.run_cli("setup", self.mat, "--days", "5")
        rc, out = self.run_cli("variant", "q001")
        self.assertIn("Variant q001v1", out)
        self.assertIn("Change one condition only", out)
        self.assertIn("How this teacher writes questions", out)  # a practice-exam problem as the style model
        self.assertIn("python coach.py answer q001v1 right|wrong", out.splitlines()[-1])
        rc, out = self.run_cli("variant", "q001", "--text", "Same sphere, but rho = alpha r. Find E inside.")
        self.assertIn("q001v2", out)

        rc, out = self.run_cli("grade", "q001v2", "rho r / 3 epsilon0")
        self.assertIn("no reference answer in the materials", out)
        rc, out = self.run_cli("answer", "q001v2", "wrong", "--tag", "substituted into a result formula")
        self.assertIn("Recorded: q001v2 wrong", out)
        rc, out = self.run_cli("tag", "q001", "substituted into a result formula")
        self.assertIn("Recurring mistakes: substituted into a result formula ×2", out)

        rc, out = self.run_cli("mistakes")
        self.assertIn("q001v2 ×1 (variant of q001)", out)
        self.assertIn("rho = alpha r", out)
        rc, out = self.run_cli("status")
        self.assertIn("Recurring mistakes: substituted into a result formula ×2", out)
        self.run_cli("cheatsheet")
        sheet = open(os.path.join(self.ws, "cheatsheet.md"), encoding="utf-8").read()
        self.assertIn("substituted into a result formula ×2", sheet)
        self.assertIn("[q001v2] ⚠️ variant of q001: Same sphere, but rho = alpha r", sheet)
        self.assertIn("Problem index", sheet)
        self.assertIn("[q003]", sheet)

        rc, out = self.run_cli("variant", "q999")
        self.assertEqual(rc, 2)

    def test_no_variant_prompt_the_day_before_the_exam(self):
        self.run_cli("setup", self.mat, "--days", "1")
        rc, out = self.run_cli("next")
        self.assertIn("→ python coach.py next", out.splitlines()[-1])

    def test_page_command(self):
        self.run_cli("setup", self.mat)
        rc, out = self.run_cli("page", "lec1_electrostatics.md", "1")
        self.assertEqual(rc, 0)
        self.assertIn("<<<MATERIAL", out)
        self.assertIn("Faraday", out)
        rc, out = self.run_cli("page", "lec1_electrostatics.md", "9")
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
