"""Build the Data Avengers question bank.

Runs every reference solution (SQL on SQLite, Python with pandas/numpy),
captures the real output, and writes:
  Day-XX/questions.md          questions + examples / expected output
  solutions/Day-XX_solutions.md reference solutions + verified output
  README.md                    roadmap and how-to
  datasets/README.md           schema overview
"""
import contextlib, csv, io, os, pathlib, sqlite3, sys, tempfile, textwrap
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
QDIR = ROOT / "Practise_Questions"
RAW = "https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets"
sys.path.insert(0, str(HERE))
from qbank import DAYS
import week1, week2, week3, week4  # noqa: F401  (registers the days)

SCHEMA = (ROOT / "datasets" / "practice_db.sql").read_text()
pd.set_option("display.width", 120)
LEVEL_ICON = {"Easy": "🟢 Easy", "Medium": "🟠 Medium", "Hard": "🔴 Hard"}


def md_table(cols, rows):
    def fmt(v):
        if v is None:
            return "NULL"
        return str(v)
    head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    if not rows:
        return head + "| " + " | ".join("" for _ in cols) + " |\n\n*(empty result — no rows)*"
    return head + "\n".join("| " + " | ".join(fmt(v) for v in r) + " |" for r in rows)


def run_sql(q):
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    cur = con.execute(q)
    cols = [d[0] for d in cur.description]
    return md_table(cols, cur.fetchall())


def fmt_py(v):
    if isinstance(v, (pd.DataFrame, pd.Series)):
        return v.to_string()
    return repr(v)


def run_py(q):
    ns = {"pd": pd, "np": np}
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        cwd = os.getcwd(); os.chdir(tmp)
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                if q["given"]:
                    exec(q["given"], ns)
                exec(q["sol"], ns)
                for call in q["calls"]:
                    out.append((call, fmt_py(eval(call, ns))))
        finally:
            os.chdir(cwd)
    return out


def header(i, q):
    return f"### Q{i}. {q['title']}\n\n**Level:** {LEVEL_ICON[q['level']]} · **Language:** {q['lang']} · **Type:** {q['kind']}" + (
        f" · **Practice link:** {q['ref']}" if q.get("ref") else "")


def build_day(d):
    qs = d["qs"]
    levels = [q["level"] for q in qs]
    assert levels == ["Easy"] * 3 + ["Medium"] * 2 + ["Hard"] * 2, (d["n"], levels)
    tag = f"Day-{d['n']:02d}"
    qmd = [f"# {tag} — {d['title']}\n",
           f"**Python topic:** {d['py']}  \n**SQL topic:** {d['sql']}  \n"
           f"**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)\n",
           "| # | Question | Level | Language | Type |\n|---|---|---|---|---|"]
    for i, q in enumerate(qs, 1):
        qmd.append(f"| Q{i} | {q['title']} | {q['level']} | {q['lang']} | {q['kind']} |")
    qmd.append("\n> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). "
               "Python questions are self-contained — copy the starter code where given.\n")
    smd = [f"# {tag} — Solutions\n", f"Questions: [../Practise_Questions/{tag}/questions.md](../Practise_Questions/{tag}/questions.md)\n",
           "> Try every question yourself first. All outputs below were produced by actually running these solutions.\n"]

    for i, q in enumerate(qs, 1):
        qmd.append("---\n\n" + header(i, q) + "\n\n" + q["text"] + "\n")
        smd.append("---\n\n" + header(i, q) + "\n")
        if q["lang"] == "SQL":
            res = run_sql(q["sol"])
            qmd.append("**Expected output:**\n\n" + res + "\n")
            smd.append("```sql\n" + q["sol"] + "\n```\n\n**Output:**\n\n" + res + "\n")
            if q.get("note"):
                smd.append("> 💡 " + q["note"] + "\n")
        else:
            if q["given"]:
                qmd.append("**Starter code:**\n\n```python\n" + q["given"] + "\n```\n")
            outs = run_py(q)
            ex = "\n".join(f">>> {c}\n{o}" for c, o in outs)
            qmd.append("**Examples:**\n\n```python\n" + ex + "\n```\n")
            code = (q["given"] + "\n\n" if q["given"] else "") + q["sol"]
            smd.append("```python\n" + code + "\n```\n\n**Verified output:**\n\n```python\n" + ex + "\n```\n")
    (QDIR / tag).mkdir(parents=True, exist_ok=True)
    (QDIR / tag / "questions.md").write_text("\n".join(qmd) + "\n")
    (ROOT / "solutions").mkdir(exist_ok=True)
    (ROOT / "solutions" / f"{tag}_solutions.md").write_text("\n".join(smd) + "\n")
    return qs


def main():
    days = [DAYS[k] for k in sorted(DAYS)]
    assert [d["n"] for d in days] == list(range(1, 31)), sorted(DAYS)
    counts = {"Python": 0, "SQL": 0}
    kinds = {}
    for d in days:
        for q in build_day(d):
            counts[q["lang"]] += 1
            kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print("days:", len(days), "questions:", sum(counts.values()), counts, kinds)


if __name__ == "__main__":
    main()


def write_readmes():
    days = [DAYS[k] for k in sorted(DAYS)]
    weeks = {1: "Week 1 — Python & SQL foundations", 8: "Week 2 — Functions, files, OOP & joins",
             15: "Week 3 — NumPy, pandas & advanced SQL", 22: "Week 4 — Analytics, statistics & capstone"}
    rows = []
    for d in days:
        if d["n"] in weeks:
            rows.append(f"| **{weeks[d['n']]}** | | | |")
        tag = f"Day-{d['n']:02d}"
        rows.append(f"| [{tag}](Practise_Questions/{tag}/questions.md) | {d['title']} | {d['py']} | {d['sql']} |")
    roadmap = "| Day | Theme | Python | SQL |\n|---|---|---|---|\n" + "\n".join(rows)
    readme = (HERE / "README_template.md").read_text().replace("{{ROADMAP}}", roadmap)
    (ROOT / "README.md").write_text(readme)

    con = sqlite3.connect(":memory:"); con.executescript(SCHEMA)
    lines = ["# Practice Database\n",
             "All SQL questions use **one shared dataset**: [`practice_db.sql`](practice_db.sql) — a small *Avenger Mart* "
             "e-commerce + HR database. Load it once and reuse it every day.\n",
             "## Load it\n",
             "```bash\n# SQLite (no install needed on macOS / most Linux)\nsqlite3 avenger_mart.db < datasets/practice_db.sql\n\n"
             "# MySQL 8+\nmysql -u <user> -p <database> < datasets/practice_db.sql\n\n"
             "# PostgreSQL\npsql -d <database> -f datasets/practice_db.sql\n```\n",
             "## Public download links\n\n"
             "Every file below is public — open it in a browser, `wget`/`curl` it, or read it straight into pandas.\n\n"
             f"- Full database (SQL): [{RAW}/practice_db.sql]({RAW}/practice_db.sql)\n"
             "- One CSV per table: see the links under each table below (folder [`csv/`](csv/)).\n\n"
             "```python\nimport pandas as pd\n"
             f"BASE = \"{RAW}/csv\"\n"
             "orders = pd.read_csv(f\"{BASE}/orders.csv\")\ncustomers = pd.read_csv(f\"{BASE}/customers.csv\")\n```\n\n"
             "```bash\n# download the SQL file and load it into SQLite\n"
             f"curl -O {RAW}/practice_db.sql\nsqlite3 avenger_mart.db < practice_db.sql\n```\n",
             "Online, no install: paste the file into [sqliteonline.com](https://sqliteonline.com) or [DB Fiddle](https://www.db-fiddle.com).\n",
             "> Expected outputs in this repo were generated with **SQLite 3**. Where MySQL / PostgreSQL syntax differs "
             "(dates, string concatenation, INSTR), the solution file gives the equivalent.\n",
             "## Tables\n"]
    for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY rowid"):
        cols = [r[1] for r in con.execute(f"PRAGMA table_info({t})")]
        n = con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        lines.append(f"### `{t}` — {n} rows\n\n`" + "`, `".join(cols) + "`\n\n"
                     f"CSV: [csv/{t}.csv](csv/{t}.csv) · public link: {RAW}/csv/{t}.csv\n")
        allrows = con.execute(f"SELECT * FROM {t}")
        (ROOT / "datasets" / "csv").mkdir(exist_ok=True)
        with open(ROOT / "datasets" / "csv" / f"{t}.csv", "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(cols); w.writerows(allrows.fetchall())
        cur = con.execute(f"SELECT * FROM {t} LIMIT 3")
        lines.append("Sample rows:\n\n" + md_table([d[0] for d in cur.description], cur.fetchall()) + "\n")
    lines.append("## Deliberate data quirks (used in tricky questions)\n\n"
                 "- `customers`: two missing emails, one invalid email (`arjun.nair@gmail`), one upper-case email, "
                 "one lower-case name (`aditya verma`) and one city with a leading space (`' Pune'`).\n"
                 "- `employees`: Deepak has no salary (NULL); Ayesha has no department (NULL); two people share a salary of 120000.\n"
                 "- `departments`: Finance has no employees.\n"
                 "- `products`: Water Bottle is inactive and never sold; order lines can be sold below list price.\n"
                 "- `customers` 11 and 12 have never ordered.\n"
                 "- `user_logins`: user 5 has a duplicate login row.\n")
    (ROOT / "datasets" / "README.md").write_text("\n".join(lines))


write_readmes()
