"""Tiny helpers used by the week_*.py question files."""

DAYS = {}


def day(n, title, py_topic, sql_topic, questions):
    DAYS[n] = dict(n=n, title=title, py=py_topic, sql=sql_topic, qs=questions)


def P(level, kind, title, text, sol, calls, given=None, ref=None):
    """Python question.
    text  : problem statement (markdown)
    given : starter code shown to the student (data setup) and run before the solution
    sol   : reference solution (kept in solutions/)
    calls : expressions whose results become the examples / expected output
    """
    return dict(lang="Python", level=level, kind=kind, title=title, text=text.strip(),
                sol=sol.strip(), calls=calls, given=(given or "").strip(), ref=ref)


def S(level, kind, title, text, sol, ref=None, note=None):
    """SQL question run against datasets/practice_db.sql."""
    return dict(lang="SQL", level=level, kind=kind, title=title, text=text.strip(),
                sol=sol.strip(), ref=ref, note=note)
