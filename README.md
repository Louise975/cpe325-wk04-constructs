# CPE325.23 Week 4 Lab - Programming Constructs
## Team
- John Louise Layno (role: tester)
- Jeverly Golpa (role: coder)
- Jerson Fernandez (role: recorder)
## Environment (exact versions)
- Python: 3.14.2 (run: python --version)
- Editor: <Jerson + 3.14.2>
- OS: <Windows 10 >
## How to run
```bash
python --version

python src/clinic_report.py
if this command does not work, tyoe "cd src" then enter. then type python clinic_report.py
```
## Plan (before coding)
- Problem: return total, average, and zero-day count for 7 daily clinic counts.
- Functions: total_patients(days), average_patients(days), zero_days(days)
- Chosen style: procedural 
- Reason (tied to a limit/requirement): it showcases a simpler way to read a code from top to bottom without requiring such commplex classes and objects.
## Justification (5-8 sentences)
Which style did you use, and how is it different from the other style?
-I used the explicit loop style: each function iterates with a for loop and a running variable (total, count).
The alternative built-in style would use one-liners: sum(days), days.count(0), sum(days) / len(days).
The loop style is more verbose but shows exactly how the accumulator changes each iteration; the built-in style is shorter and less error-prone.

What was easier to read, test, or change?
Read: the loop style is easier for a beginner because the logic is spelled out step-by-step.
Test: the built-in style is easier to test  fewer lines, fewer ways to introduce a bug.
Change: the built-in style is easier to change because there is less code to break when adding a new requirement.

One limit that mattered: Sticking to basic Python (no NumPy, pandas, or other libraries) 
-ruled out vectorized operations and forced a per-element approach.

One thing you have not tested yet, and how you would test it:
Not tested: passing an empty list — average_patients([]) raises a ZeroDivisionError because len(days) is 0.
How to test: add a guard clause (if not days: return 0) and write a unit test: assert average_patients([]) == 0. Alternatively, run it inside a try/except ZeroDivisionError block to confirm the current behavior.
## Evidence
- Test cases: tests/test_cases.md
- Actual run output: evidence/run_output.txt
