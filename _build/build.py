"""Build the Data Avengers question bank.

Runs every reference solution (SQL on SQLite, Python with pandas/numpy),
captures the real output, and writes:
  Day-XX/questions.md          questions + examples / expected output
  Answers/Day-XX/answers.md     reference solutions + verified output
  README.md                    roadmap and how-to
  datasets/README.md           schema overview
"""
import contextlib, csv, io, os, pathlib, sqlite3, sys, tempfile, textwrap
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
QDIR = ROOT / "Practise_Questions"
ADIR = ROOT / "Answers"
RAW = "https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets"
sys.path.insert(0, str(HERE))
from qbank import DAYS
import week1, week2, week3, week4  # noqa: F401  (registers the days)

SCHEMA = (ROOT / "datasets" / "AvengerMart_Database.sql").read_text()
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


V2_DAYS = set(range(1, 31))  # every day: separate Python / SQL parts, explicit Input + Test cells


def auto_input_test(q):
    """For questions written with `calls`, lift literal data out of each call into named
    Input variables and turn the calls into a Test cell of print() statements."""
    import ast, builtins
    tree = ast.parse(q["sol"])
    params, defined = {}, set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            defined.add(node.name)
        if isinstance(node, ast.FunctionDef):
            params[node.name] = [a.arg for a in node.args.args]
    reserved = defined | set(dir(builtins)) | {"pd", "np", "df"}

    def liftable(v):
        if isinstance(v, (ast.List, ast.Dict, ast.Tuple, ast.Set)):
            return True
        if isinstance(v, ast.Constant) and isinstance(v.value, str):
            return not q["given"]
        if isinstance(v, ast.Call) and ast.unparse(v.func) in ("np.array", "pd.DataFrame", "pd.Series"):
            return True
        return False

    plan = []            # (call_index, arg_slot, param_name, value_src)
    calls = [ast.parse(c, mode="eval").body for c in q["calls"]]
    for ci, c in enumerate(calls):
        if not (isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id in params):
            continue
        names = params[c.func.id]
        for ai, a in enumerate(c.args):
            if ai < len(names) and liftable(a):
                plan.append((ci, ("arg", ai), names[ai], a))
        for k in c.keywords:
            if k.arg and liftable(k.value):
                plan.append((ci, ("kw", k.arg), k.arg, k.value))
    uses = {}
    for _, _, name, _ in plan:
        uses[name] = uses.get(name, 0) + 1
    seen, lines = {}, []
    for ci, slot, name, val in plan:
        base = name + "_data" if name in reserved else name
        seen[base] = seen.get(base, 0) + 1
        var = f"{base}_{seen[base]}" if uses[name] > 1 else base
        src = ast.unparse(val)
        if len(src) > 88 and isinstance(val, (ast.List, ast.Tuple)) and val.elts:
            o, c_ = ("[", "]") if isinstance(val, ast.List) else ("(", ")")
            src = o + "\n" + "".join(f"    {ast.unparse(e)},\n" for e in val.elts) + c_
        elif len(src) > 88 and isinstance(val, ast.Dict):
            src = "{\n" + "".join(f"    {ast.unparse(k)}: {ast.unparse(v)},\n" for k, v in zip(val.keys, val.values)) + "}"
        lines.append(f"{var} = {src}")
        c = calls[ci]
        node = ast.Name(id=var, ctx=ast.Load())
        if slot[0] == "arg":
            c.args[slot[1]] = node
        else:
            for k in c.keywords:
                if k.arg == slot[1]:
                    k.value = node
    given = q["given"]
    imports = [imp for tag, imp in (("np.", "import numpy as np"), ("pd.", "import pandas as pd"))
               if tag in "\n".join(lines) + given and imp not in given]
    parts = []
    if imports:
        parts.append("\n".join(imports))
    if given:
        parts.append(given)
    if lines:
        parts.append("# Input data\n" + "\n".join(lines))
    if not parts:
        parts.append("# No separate input data — the Test cell passes the values directly.")
    test = "\n".join(f"print({ast.unparse(c)})" for c in calls)
    return "\n\n".join(parts), test
DATASET_NAMES = {   # table -> (friendly dataset name, CSV file name)
    "customers":   ("Customer Master",        "AvengerMart_Customers.csv"),
    "products":    ("Product Catalogue",      "AvengerMart_Products.csv"),
    "orders":      ("Orders",                 "AvengerMart_Orders.csv"),
    "order_items": ("Order Line Items",       "AvengerMart_Order_Items.csv"),
    "departments": ("Departments",            "AvengerMart_Departments.csv"),
    "employees":   ("Employee Directory",     "AvengerMart_Employees.csv"),
    "web_events":  ("Website Funnel Events",  "AvengerMart_Web_Events.csv"),
    "daily_sales": ("Daily Store Sales",      "AvengerMart_Daily_Store_Sales.csv"),
    "user_logins": ("User Logins",            "AvengerMart_User_Logins.csv"),
}
CSV = {t: f for t, (_, f) in DATASET_NAMES.items()}
ZIP_NAME = "AvengerMart_Datasets.zip"
TABLES = [r[0] for r in sqlite3.connect(":memory:").executescript(SCHEMA).execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY rowid")]


def run_py_test(q):
    """Run input + solution + test code; return what the test code prints."""
    ns = {"pd": pd, "np": np}
    with tempfile.TemporaryDirectory() as tmp:
        cwd = os.getcwd(); os.chdir(tmp)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(q["given"], ns)
                exec(q["sol"], ns)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                exec(q["test"], ns)
        finally:
            os.chdir(cwd)
    return buf.getvalue().rstrip()


def tables_used(sql):
    import re
    found = re.findall(r"(?:FROM|JOIN)\s+(\w+)", sql, flags=re.I)
    return [t for t in TABLES if t in found]


def build_day_v2(d):
    qs = d["qs"]
    tag = f"Day-{d['n']:02d}"
    py = [q for q in qs if q["lang"] == "Python"]
    for q in py:
        if not q["test"]:
            q["given"], q["test"] = auto_input_test(q)
    sq = [q for q in qs if q["lang"] == "SQL"]
    def mix(group):
        c = {lv: sum(q["level"] == lv for q in group) for lv in ("Easy", "Medium", "Hard")}
        return " · ".join(f"{n} {lv}" for lv, n in c.items() if n)
    qmd = [f"# {tag} — {d['title']}\n",
           "| | Topic | Questions |\n|---|---|---|\n"
           f"| 🐍 **Python** | {d['py']} | {len(py)} ({mix(py)}) |\n"
           f"| 🗄️ **SQL** | {d['sql']} | {len(sq)} ({mix(sq)}) |\n",
           "**Contents**\n"]
    for i, q in enumerate(py, 1):
        qmd.append(f"- 🐍 [PY-{i} · {q['title']}](#py-{i}) — {q['level']} · {q['kind']}")
    for i, q in enumerate(sq, 1):
        qmd.append(f"- 🗄️ [SQL-{i} · {q['title']}](#sql-{i}) — {q['level']} · {q['kind']}")
    smd = [f"# {tag} — Answers\n",
           f"Questions: [Practise_Questions/{tag}/questions.md](../../Practise_Questions/{tag}/questions.md)\n",
           "> Try every question yourself first. All outputs below were produced by actually running these solutions.\n"]

    def meta(q):
        return (f"**Level:** {LEVEL_ICON[q['level']]} · **Type:** {q['kind']}"
                + (f" · **Practice link:** {q['ref']}" if q.get("ref") else ""))

    # ---------------- Part A: Python ----------------
    part_a = ("\n---\n\n# 🐍 Part A — Python\n\n"
              "> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → "
              "write your function in the next cell → paste the **Test** cell and run it → "
              "compare with the **Expected output**.\n")
    qmd.append(part_a); smd.append("\n---\n\n# 🐍 Part A — Python\n")
    for i, q in enumerate(py, 1):
        out = run_py_test(q)
        h = f'<a id="py-{i}"></a>\n\n## 🐍 PY-{i} · {q["title"]}\n\n{meta(q)}\n'
        qmd.append("---\n\n" + h + "\n" + q["text"] + "\n")
        qmd.append("**Input** — run this first:\n\n```python\n" + q["given"] + "\n```\n")
        qmd.append("**Test** — run this after writing your function:\n\n```python\n" + q["test"] + "\n```\n")
        qmd.append("**Expected output:**\n\n```text\n" + out + "\n```\n")
        smd.append("---\n\n" + h)
        smd.append("```python\n" + q["given"] + "\n\n" + q["sol"] + "\n\n" + q["test"] + "\n```\n\n"
                   "**Verified output:**\n\n```text\n" + out + "\n```\n")

    # ---------------- Part B: SQL ----------------
    used = [t for t in TABLES if any(t in tables_used(q["sol"]) for q in sq)]
    day_csvs = " · ".join(f"[{CSV[t]}](../../datasets/csv/{CSV[t]})" for t in used)
    part_b = ("\n---\n\n# 🗄️ Part B — SQL\n\n"
              "> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once "
              "(SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). "
              "Write each query, run it, and match the **Expected output** table exactly — same columns, same order.\n"
              "> **CSV files** for today's tables: " + day_csvs + "\n")
    qmd.append(part_b); smd.append("\n---\n\n# 🗄️ Part B — SQL\n")
    for i, q in enumerate(sq, 1):
        res = run_sql(q["sol"])
        tb = ", ".join(f"[`{t}`](../../datasets/csv/{CSV[t]})" for t in tables_used(q["sol"]))
        h = f'<a id="sql-{i}"></a>\n\n## 🗄️ SQL-{i} · {q["title"]}\n\n{meta(q)} · **Table(s):** {tb}\n'
        qmd.append("---\n\n" + h + "\n" + q["text"] + "\n")
        qmd.append("**Expected output:**\n\n" + res + "\n")
        smd.append("---\n\n" + h)
        smd.append("```sql\n" + q["sol"] + "\n```\n\n**Output:**\n\n" + res + "\n")
        if q.get("note"):
            smd.append("> 💡 " + q["note"] + "\n")
    (QDIR / tag).mkdir(parents=True, exist_ok=True)
    (QDIR / tag / "questions.md").write_text("\n".join(qmd) + "\n")
    qmd.append(f"\n---\n\n✅ Done? Check your work in [Answers/{tag}/answers.md](../../Answers/{tag}/answers.md)\n")
    (QDIR / tag / "questions.md").write_text("\n".join(qmd) + "\n")
    (ADIR / tag).mkdir(parents=True, exist_ok=True)
    (ADIR / tag / "answers.md").write_text("\n".join(smd) + "\n")
    return qs


def build_day(d):
    qs = d["qs"]
    levels = [q["level"] for q in qs]
    assert levels == ["Easy"] * 3 + ["Medium"] * 2 + ["Hard"] * 2, (d["n"], levels)
    if d["n"] in V2_DAYS:
        return build_day_v2(d)
    tag = f"Day-{d['n']:02d}"
    qmd = [f"# {tag} — {d['title']}\n",
           f"**Python topic:** {d['py']}  \n**SQL topic:** {d['sql']}  \n"
           f"**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)\n",
           "| # | Question | Level | Language | Type |\n|---|---|---|---|---|"]
    for i, q in enumerate(qs, 1):
        qmd.append(f"| Q{i} | {q['title']} | {q['level']} | {q['lang']} | {q['kind']} |")
    qmd.append("\n> SQL questions use the shared database in [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql). "
               "Python questions are self-contained — copy the starter code where given.\n")
    smd = [f"# {tag} — Answers\n", f"Questions: [Practise_Questions/{tag}/questions.md](../../Practise_Questions/{tag}/questions.md)\n",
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
    qmd.append(f"\n---\n\n✅ Done? Check your work in [Answers/{tag}/answers.md](../../Answers/{tag}/answers.md)\n")
    (QDIR / tag / "questions.md").write_text("\n".join(qmd) + "\n")
    (ADIR / tag).mkdir(parents=True, exist_ok=True)
    (ADIR / tag / "answers.md").write_text("\n".join(smd) + "\n")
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
    con0 = sqlite3.connect(":memory:"); con0.executescript(SCHEMA)
    ds = ["| Dataset | SQL table | Rows | Columns | CSV file |", "|---|---|---|---|---|"]
    for t in TABLES:
        cols = [r[1] for r in con0.execute(f"PRAGMA table_info({t})")]
        n = con0.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        ds.append(f"| **{DATASET_NAMES[t][0]}** | `{t}` | {n} | {', '.join(cols)} | [{CSV[t]}](datasets/csv/{CSV[t]}) |")
    ds.append(f"\n**All tables in one SQL file:** [AvengerMart_Database.sql](datasets/AvengerMart_Database.sql) · "
              f"**Everything in one download:** [{ZIP_NAME}](datasets/{ZIP_NAME}) (9 CSVs + SQL file + data guide)")
    readme = (HERE / "README_template.md").read_text().replace("{{ROADMAP}}", roadmap).replace("{{DATASETS}}", "\n".join(ds))
    (ROOT / "README.md").write_text(readme)

    con = sqlite3.connect(":memory:"); con.executescript(SCHEMA)
    lines = ["# Practice Database\n",
             "All SQL questions use **one shared dataset**: [`AvengerMart_Database.sql`](AvengerMart_Database.sql) — a small *Avenger Mart* "
             "e-commerce + HR database. Load it once and reuse it every day.\n",
             "## Load it\n",
             "```bash\n# SQLite (no install needed on macOS / most Linux)\nsqlite3 avenger_mart.db < datasets/AvengerMart_Database.sql\n\n"
             "# MySQL 8+\nmysql -u <user> -p <database> < datasets/AvengerMart_Database.sql\n\n"
             "# PostgreSQL\npsql -d <database> -f datasets/AvengerMart_Database.sql\n```\n",
             "## Public download links\n\n"
             "Every file below is public — open it in a browser, `wget`/`curl` it, or read it straight into pandas.\n\n"
             f"- Full database (SQL): [{RAW}/AvengerMart_Database.sql]({RAW}/AvengerMart_Database.sql)\n"
             "- One CSV per table: see the links under each table below (folder [`csv/`](csv/)).\n\n"
             "```python\nimport pandas as pd\n"
             f"BASE = \"{RAW}/csv\"\n"
             "orders = pd.read_csv(f\"{BASE}/AvengerMart_Orders.csv\")\ncustomers = pd.read_csv(f\"{BASE}/AvengerMart_Customers.csv\")\n```\n\n"
             "```bash\n# download the SQL file and load it into SQLite\n"
             f"curl -O {RAW}/AvengerMart_Database.sql\nsqlite3 avenger_mart.db < AvengerMart_Database.sql\n```\n",
             "Online, no install: paste the file into [sqliteonline.com](https://sqliteonline.com) or [DB Fiddle](https://www.db-fiddle.com).\n",
             "> Expected outputs in this repo were generated with **SQLite 3**. Where MySQL / PostgreSQL syntax differs "
             "(dates, string concatenation, INSTR), the solution file gives the equivalent.\n",
             "## Tables\n"]
    for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY rowid"):
        cols = [r[1] for r in con.execute(f"PRAGMA table_info({t})")]
        n = con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        lines.append(f"### {DATASET_NAMES[t][0]} — table `{t}` — {n} rows\n\n`" + "`, `".join(cols) + "`\n\n"
                     f"CSV: [csv/{CSV[t]}](csv/{CSV[t]}) · public link: {RAW}/csv/{CSV[t]}\n")
        allrows = con.execute(f"SELECT * FROM {t}")
        (ROOT / "datasets" / "csv").mkdir(exist_ok=True)
        with open(ROOT / "datasets" / "csv" / CSV[t], "w", newline="") as fh:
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
    lines.insert(2, f"**Download everything at once:** [{ZIP_NAME}]({ZIP_NAME}) — all 9 CSV files, the SQL file and this guide.\n")
    (ROOT / "datasets" / "README.md").write_text("\n".join(lines))
    import zipfile
    zpath = ROOT / "datasets" / ZIP_NAME
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in [ROOT / "datasets" / "README.md", ROOT / "datasets" / "AvengerMart_Database.sql"] + \
                 [ROOT / "datasets" / "csv" / CSV[t] for t in TABLES]:
            info = zipfile.ZipInfo("AvengerMart_Datasets/" + (f"csv/{f.name}" if f.parent.name == "csv" else f.name),
                                   date_time=(2025, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, f.read_bytes())


write_readmes()
