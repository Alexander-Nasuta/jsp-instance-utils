"""
Generates the pages of the section 'Instances by Family' of the documentation.

For each family in FAMILIES, a page with a table of the instances and one page per instance is written to
'docs/source/instances-by-family'. Run this script again after changing the instances or the templates:

    python docs/generate_instance_pages.py

The package jsp-vis is required to render the gantt charts.
"""
import contextlib
import html
import io
import json
import os
import pathlib as pl
import re
import runpy
from unittest import mock

PROJECT_PATH = pl.Path(__file__).resolve().parent.parent
RESOURCES_PATH = PROJECT_PATH / "resources"
OUTPUT_PATH = PROJECT_PATH / "docs" / "source" / "instances-by-family"

# original files of the instances whose .txt files are not part of this project because of their size
SCHEDULING_LAB_URL = ("https://raw.githubusercontent.com/SchedulingLab/jsp-instances/"
                      "729a14c47a1cbe6aacbd2d75bdee069e566cbd95/{path}")

# name of the family -> (description, reference). The generated instances ('gen') are skipped because of their number.
FAMILIES = {
    "abz": (
        "The `abz` instances were introduced by Adams, Balas and Zawack in 1988.",
        "Adams J, Balas E, Zawack D (1988). “The Shifting Bottleneck Procedure for Job Shop Scheduling.” "
        "Management Science, 34(3), 391-401. doi:[10.1287/mnsc.34.3.391](https://doi.org/10.1287/mnsc.34.3.391).",
    ),
    "dmu": (
        "The `dmu` instances were introduced by Demirkol, Mehta and Uzsoy in 1998.",
        "Demirkol E, Mehta SV, Uzsoy R (1998). “Benchmarks for Shop Scheduling Problems.” European Journal of "
        "Operational Research (EJOR), 109(1), 137-141. "
        "doi:[10.1016/S0377-2217(97)00019-2](https://doi.org/10.1016/S0377-2217%2897%2900019-2).",
    ),
    "ft": (
        "The `ft` instances were introduced by Fisher and Thompson in 1963. "
        "They are among the oldest and most frequently used benchmark instances for the job shop scheduling problem.",
        "Fisher H, Thompson GL (1963). “Probabilistic Learning Combinations of Local Job-Shop Scheduling Rules.” "
        "In Muth JF, Thompson GL (eds.), Industrial Scheduling, 225-251. Prentice-Hall, Englewood Cliffs, NJ, USA.",
    ),
    "ko": (
        "The `ko` instances are large instances, that were introduced by Da Col and Teppan in 2021. "
        "Their optimal makespan is known by construction. The jobs have different numbers of operations and can visit a "
        "machine more than once.",
        "Da Col G, Teppan E (2021). “Large-Scale Benchmarks for the Job Shop Scheduling Problem.” "
        "[arXiv abs/2102.08778](https://arxiv.org/abs/2102.08778).",
    ),
    "la": (
        "The `la` instances were introduced by Lawrence in 1984.",
        "Lawrence SR (1984). Resource Constrained Project Scheduling: An Experimental Investigation of Heuristic "
        "Scheduling Techniques (Supplement). Ph.D. thesis, Graduate School of Industrial Administration (GSIA), "
        "Carnegie-Mellon University, Pittsburgh, PA, USA.",
    ),
    "lta": (
        "The `lta` instances are large instances, that were introduced by Da Col and Teppan in 2021. "
        "They extend the `ta` benchmark by Taillard to up to 1000 jobs and 1000 machines.",
        "Da Col G, Teppan E (2021). “Large-Scale Benchmarks for the Job Shop Scheduling Problem.” "
        "[arXiv abs/2102.08778](https://arxiv.org/abs/2102.08778).",
    ),
    "mt": (
        "The `mt` instances are industry instances, that were introduced by Boveroux, Ernst and Louveaux in 2025. "
        "The jobs have different numbers of operations and can visit a machine more than once.",
        "Boveroux L, Ernst D, Louveaux Q (2025). “Investigating the Monte-Carlo Tree Search Approach for the Job Shop "
        "Scheduling Problem.” EURO Journal on Computational Optimization, 13, 100118. "
        "doi:[10.1016/j.ejco.2025.100118](https://doi.org/10.1016/j.ejco.2025.100118).",
    ),
    "orb": (
        "The `orb` instances were introduced by Applegate and Cook in 1991. They were generated in Bonn in 1986.",
        "Applegate DL, Cook WJ (1991). “A Computational Study of the Job-Shop Scheduling Problem.” ORSA Journal on "
        "Computing, 3(2), 149-156. doi:[10.1287/ijoc.3.2.149](https://doi.org/10.1287/ijoc.3.2.149).",
    ),
    "swv": (
        "The `swv` instances were introduced by Storer, Wu and Vaccari in 1992.",
        "Storer RH, Wu SD, Vaccari R (1992). “New Search Spaces for Sequencing Problems with Application to Job Shop "
        "Scheduling.” Management Science, 38(10), 1495-1509. "
        "doi:[10.1287/mnsc.38.10.1495](https://doi.org/10.1287/mnsc.38.10.1495).",
    ),
    "ta": (
        "The `ta` instances were introduced by Taillard in 1993.",
        "Taillard ÉD (1993). “Benchmarks for Basic Scheduling Problems.” European Journal of Operational Research "
        "(EJOR), 64(2), 278-285. doi:[10.1016/0377-2217(93)90182-M](https://doi.org/10.1016/0377-2217%2893%2990182-M).",
    ),
    "yn": (
        "The `yn` instances were introduced by Yamada and Nakano in 1992.",
        "Yamada T, Nakano R (1992). “A Genetic Algorithm Applicable to Large-Scale Job-Shop Instances.” In Männer R, "
        "Manderick B (eds.), Proceedings of Parallel Problem Solving from Nature 2 (PPSN II), September 28-30, 1992, "
        "Brussels, Belgium, 281-290.",
    ),
}

# families with jobs that have different numbers of operations
PADDED_FAMILIES = ["ko", "mt"]

# larger solutions are not displayed on the pages
MAX_GANTT_CHART_ROWS = 50  # jobs and machines
MAX_DATAFRAME_ROWS = 1000
MAX_TEXT_LINES = 100
MAX_TEXT_SIZE = 50_000
# larger files are linked instead of being part of the documentation
MAX_DOWNLOAD_SIZE = 1_000_000
SOLUTION_URL = ("https://github.com/Alexander-Nasuta/jsp-instance-utils/raw/main/"
                "resources/jsp_instances_solutions/{family}/{name}/{file}")

# width of the gantt charts in characters
GANTT_CHART_WIDTH = 90

INDEX_TEMPLATE = """# Instances by Family

The instances of this package are grouped into families.
The page of each family lists its instances. The page of each instance contains the instance in the standard and in the
Taillard format and shows how to load it.

The bounds are taken from [JSPLib](https://jsplib.org). The generated instances `gen0001` to `gen4225` are not listed here
because of their large number.

```{{toctree}}
:maxdepth: 2

{families}
```
"""

FAMILY_TEMPLATE = """# {family}

{description}

|Instance|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|:---|---:|---:|---:|---:|:---:|
{rows}

**Reference:** {reference}

```{{toctree}}
:hidden:

{instances}
```
"""

INSTANCE_TEMPLATE = """## Instance `{name}`

|Jobs|Machines|Lower bound|Best known makespan|Optimal|
|---:|---:|---:|---:|:---:|
|{jobs}|{machines}|{lower_bound}|{upper_bound}|{optimal}|

### Standard Format

The first line contains the number of jobs and the number of machines. Each following line describes a job as pairs of
machine and processing time. The machines are indexed starting from 0.

{standard}

### Taillard Format

{taillard}

### Python Import

{padding_note}```python
from jsp_instance_utils.instances import {name}, {name}_makespan, {name}_makespan_is_optimal

machine_matrix, processing_times = {name}
```

```python
from jsp_instance_utils.instance_loader import load_instance

{name} = load_instance("{name}")

machine_matrix, processing_times = {name}
```

### Solution

{solution}
"""

SOLUTION_TEXT_DESCRIPTION = """#### Text Format

Each line contains the order of the jobs on a machine: the first line belongs to machine 0, the second line to machine 1,
and so on. The jobs are indexed starting from 0. Each operation starts as early as possible."""

SOLUTION_DATAFRAME_DESCRIPTION = """#### DataFrame Format

The solution as pandas dataframe with the start and finish time of each operation. Running the code plots the gantt chart in
the console."""

SOLUTION_LOADER_TEMPLATE = """#### Loading the Solution

The start times of the operations are also part of this package:

```python
from jsp_instance_utils.solution_loader import load_solution

start_times = load_solution("{name}")
```"""

SOLUTION_LARGE = "This solution is too large to be displayed here."

SOLUTION_NOT_AVAILABLE = "There is no solution for this instance in this project."

FILE_TEMPLATE = """```{{literalinclude}} ../../../../resources/jsp_instances/{directory}/{name}.txt
:language: none
```

{{download}}`Download {name} in {label} format (.txt) <../../../../resources/jsp_instances/{directory}/{name}.txt>`"""

LARGE_FILE_TEMPLATE = """This instance is too large to be displayed here.

[Download {name} in standard format (.txt)]({url})"""

TAILLARD_DESCRIPTION = """The first line contains the number of jobs and the number of machines. It is followed by a matrix with the processing
times and a matrix with the machine order, with one line per job. The machines are indexed starting from 1."""

TAILLARD_LARGE = "This instance is too large to be displayed here."

TAILLARD_NOT_AVAILABLE = """The Taillard format is not available for this instance, because it requires that all jobs have the same number of
operations."""

PADDING_NOTE = """The jobs of this instance have different numbers of operations. Shorter jobs are padded with `-1` in both matrices, see
[Usage](../../usage.md). The number of machines is available as `{name}_n_machines`.

"""


def load_all_details() -> dict[str, dict]:
    """returns the size and the bounds of all instances (and the path of the original file for the large instances)."""
    details_path = RESOURCES_PATH / "jps_instance_details"
    all_details = json.loads((details_path / "benchmark_details.json").read_text())
    for file in ["industry.json", "large.json"]:
        for entry in json.loads((details_path / "scheduling_lab" / file).read_text()):
            optimum = entry["optimum"]
            all_details[entry["name"]] = {
                "jobs": entry["jobs"],
                "machines": entry["machines"],
                "lower_bound": entry["bounds"]["lower"] if optimum is None else optimum,
                "upper_bound": entry["bounds"]["upper"] if optimum is None else optimum,
                "path": entry["path"],
            }
    # use the best known bounds
    for name, bounds in json.loads((details_path / "bounds.json").read_text())["bounds"].items():
        all_details[name].update(bounds)
    return all_details


def load_solution_details() -> dict[str, dict]:
    """returns the makespan and the source of all solutions in 'resources/jsp_instances_solutions'."""
    readme = (RESOURCES_PATH / "jsp_instances_solutions" / "README.md").read_text()
    return {
        name: {"makespan": int(makespan), "source": source}
        for name, makespan, source in re.findall(r"^\|(\w+\d)\|(\d+)\|\d+\|(.+)\|$", readme, re.MULTILINE)
    }


def render_solution_download(name: str, family: str, file: pl.Path, label: str) -> str:
    """renders the download link of a solution file."""
    text = f"Download the solution of {name} in {label} format ({file.suffix})"
    if file.stat().st_size > MAX_DOWNLOAD_SIZE:
        return f"[{text}]({SOLUTION_URL.format(family=family, name=name, file=file.name)})"
    return f"{{download}}`{text} <../../../../resources/jsp_instances_solutions/{family}/{name}/{file.name}>`"


def render_solution(name: str, family: str, details: dict, solution: dict) -> str:
    """renders the section of a solution. The gantt chart and the files are only displayed if they are not too large."""
    solution_path = RESOURCES_PATH / "jsp_instances_solutions" / family / name
    text_file, python_file = solution_path / f"{name}_solution.txt", solution_path / f"{name}_solution.py"
    include = f"```{{literalinclude}} ../../../../resources/jsp_instances_solutions/{family}/{name}/"
    lines = text_file.read_text().splitlines()
    n_operations = sum(len(line.split()) for line in lines)

    makespan = f"{solution['makespan']}"
    if solution["makespan"] != details["upper_bound"]:
        makespan += f" (the best known makespan is {details['upper_bound']})"
    sections = [f"The following solution has a makespan of {makespan}. Source: {solution['source']}."]

    if max(details["jobs"], details["machines"]) <= MAX_GANTT_CHART_ROWS:
        sections.append(f"```{{raw}} html\n{render_gantt_chart(name, family)}\n```")

    sections.append(SOLUTION_TEXT_DESCRIPTION)
    if len(lines) <= MAX_TEXT_LINES and text_file.stat().st_size <= MAX_TEXT_SIZE:
        sections.append(f"{include}{text_file.name}\n:language: none\n```")
    else:
        sections.append(SOLUTION_LARGE)
    sections.append(render_solution_download(name, family, text_file, "text"))

    if python_file.exists():
        sections.append(SOLUTION_DATAFRAME_DESCRIPTION)
        if n_operations <= MAX_DATAFRAME_ROWS:
            sections.append(f"{include}{python_file.name}\n:language: python\n```")
        else:
            sections += [SOLUTION_LARGE, render_solution_download(name, family, python_file, "DataFrame")]

    if (PROJECT_PATH / "src" / "jsp_instance_utils" / "solutions" / family / f"{name}.py").exists():
        sections.append(SOLUTION_LOADER_TEMPLATE.format(name=name))
    return "\n\n".join(sections)


def render_gantt_chart(name: str, family: str) -> str:
    """renders the console gantt chart of a solution as html. The color codes of the console output become <span> elements."""
    from jsp_vis.console import gantt_chart_console

    solution = runpy.run_path(
        str(RESOURCES_PATH / "jsp_instances_solutions" / family / name / f"{name}_solution.py"))
    output = io.StringIO()
    with mock.patch.dict(os.environ, {"COLUMNS": str(GANTT_CHART_WIDTH)}), contextlib.redirect_stdout(output):
        gantt_chart_console(solution["df"], solution["num_of_machines"])

    chart, is_colored = "", False
    for part in re.split(r"(\x1b\[[0-9;]*m)", output.getvalue().strip("\n")):
        if not part.startswith("\x1b"):
            chart += html.escape(part)
            continue
        if is_colored:
            chart += "</span>"
        color = re.fullmatch(r"\x1b\[([34])8;2;(\d+);(\d+);(\d+)m", part)
        is_colored = color is not None
        if is_colored:
            layer, *rgb = color.groups()
            chart += f'<span style="{"color" if layer == "3" else "background-color"}:rgb({",".join(rgb)})">'
    if is_colored:
        chart += "</span>"
    return f'<div class="highlight"><pre style="line-height:1.2">{chart}</pre></div>'


def render_instance_page(name: str, family: str, optimal: str, details: dict, solution: dict | None) -> str:
    """renders the page of an instance. The instance is only displayed if its .txt file is part of this project."""
    has_file = {
        directory: (RESOURCES_PATH / "jsp_instances" / directory / f"{name}.txt").exists()
        for directory in ["standard", "taillard"]
    }

    if has_file["standard"]:
        standard = FILE_TEMPLATE.format(name=name, directory="standard", label="standard")
    else:
        standard = LARGE_FILE_TEMPLATE.format(name=name, url=SCHEDULING_LAB_URL.format(path=details["path"]))

    if has_file["taillard"]:
        taillard = (f"{TAILLARD_DESCRIPTION}\n\n"
                    f"{FILE_TEMPLATE.format(name=name, directory='taillard', label='Taillard')}")
    elif family in PADDED_FAMILIES:
        taillard = TAILLARD_NOT_AVAILABLE
    else:
        taillard = TAILLARD_LARGE

    return INSTANCE_TEMPLATE.format(
        name=name, optimal=optimal, jobs=details["jobs"], machines=details["machines"],
        lower_bound=details["lower_bound"], upper_bound=details["upper_bound"],
        standard=standard, taillard=taillard,
        solution=render_solution(name, family, details, solution) if solution else SOLUTION_NOT_AVAILABLE,
        padding_note=PADDING_NOTE.format(name=name) if family in PADDED_FAMILIES else "",
    )


def write_family_pages(family: str, all_details: dict[str, dict], solutions: dict[str, dict]) -> None:
    """writes the page of a family and the pages of its instances."""
    description, reference = FAMILIES[family]
    family_path = OUTPUT_PATH / family
    family_path.mkdir(parents=True, exist_ok=True)

    names = sorted(name for name in all_details if re.fullmatch(rf"{family}\d+", name))
    rows = []
    for name in names:
        details = all_details[name]
        optimal = "yes" if details["lower_bound"] == details["upper_bound"] else "unknown"
        rows.append(f"|[{name}]({name}.md)|{details['jobs']}|{details['machines']}|{details['lower_bound']}"
                    f"|{details['upper_bound']}|{optimal}|")
        (family_path / f"{name}.md").write_text(render_instance_page(name, family, optimal, details, solutions.get(name)))

    (family_path / f"{family}.md").write_text(FAMILY_TEMPLATE.format(
        family=family, description=description, reference=reference, rows="\n".join(rows),
        instances="\n".join(f"{name} <{name}>" for name in names)
    ))


if __name__ == '__main__':
    instance_details = load_all_details()
    solution_details = load_solution_details()

    for family_name in FAMILIES:
        write_family_pages(family_name, instance_details, solution_details)

    (OUTPUT_PATH / "instances-by-family.md").write_text(
        INDEX_TEMPLATE.format(families="\n".join(f"{name}/{name}" for name in sorted(FAMILIES)))
    )
