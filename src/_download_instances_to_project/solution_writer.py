"""
Writes the best available solution of each instance to 'resources/jsp_instances_solutions'. Solutions with the best known
makespan in 'bounds.json' (see bounds_downloader.py) are also written to the package 'jsp_instance_utils.solutions'.
All solutions are checked before they are written.

Solutions that were computed with OR-Tools and are already part of 'resources/jsp_instances_solutions' are kept.

    python solution_writer.py <clone of https://github.com/ScheduleOpt/benchmarks>
                              [--start-times <directory with additional start times of OR-Tools as .npy files>]
                              [--optimizizer <directory for the files of https://optimizizer.com>]

https://optimizizer.com does not state a license. Do not publish its solutions without the permission of the author.
"""
import argparse
import json
import logging
import pathlib as pl
import re
import shutil
import sys
import time
from collections.abc import Iterator

import numpy as np
import requests

from bounds_downloader import jsplib_name
from jsp_instance_utils import instances
from jsp_instance_utils.instance_loader import load_instance
from jsp_instance_utils.solution_loader import evaluate_solution
from python_file_writer import instance_family

log = logging.getLogger(__name__)

OPTIMIZIZER_URL = "https://optimizizer.com"
OR_TOOLS_SOURCE = "computed with OR-Tools (CP-SAT)"
# larger solutions are not part of the package to limit its size
MAX_OPERATIONS = 100_000
# no python files with dataframes are written for larger solutions to limit the size of the repository
MAX_DATAFRAME_OPERATIONS = 50_000

Operation = tuple[int, int]  # job and index of the operation within the job


def schedule(instance: np.ndarray, sequences: list[list[Operation]]) -> np.ndarray:
    """
    starts every operation as early as the order of the operations on the machines allows.

    :param instance:            the instance as numpy array of shape (2, n_jobs, max_operations)
    :param sequences:           the order of the operations for each machine
    :return:                    the start times as numpy array of shape (n_jobs, max_operations)
    """
    machines, processing_times = instance
    n_operations = (machines >= 0).sum(axis=1)
    start_times = np.full(machines.shape, -1)
    job_time, next_operation = [0] * len(machines), [0] * len(machines)
    machine_time, next_position = [0] * len(sequences), [0] * len(sequences)

    stack = list(range(len(sequences)))
    while stack:
        machine = stack.pop()
        sequence = sequences[machine]
        while next_position[machine] < len(sequence):
            job, operation = sequence[next_position[machine]]
            if machines[job, operation] != machine:
                raise ValueError(f"operation {operation} of job {job} is not processed on machine {machine}")
            if next_operation[job] != operation:
                break
            start = max(job_time[job], machine_time[machine])
            start_times[job, operation] = start
            job_time[job] = machine_time[machine] = start + int(processing_times[job, operation])
            next_operation[job] += 1
            next_position[machine] += 1
            if next_operation[job] < n_operations[job]:
                stack.append(int(machines[job, next_operation[job]]))
    if next_operation != n_operations.tolist():
        raise ValueError("the sequences are incomplete or contain a cycle")
    return start_times


def machine_sequences(instance: np.ndarray, start_times: np.ndarray) -> list[list[Operation]]:
    """returns the order of the operations for each machine."""
    machines, processing_times = instance
    jobs, operations = np.nonzero(machines >= 0)
    machine, start = machines[jobs, operations], start_times[jobs, operations]
    finish = start + processing_times[jobs, operations]
    order = np.lexsort((operations, finish, start, machine))
    sequences = [[] for _ in range(int(machines.max()) + 1)]
    for m, job, operation in zip(machine[order].tolist(), jobs[order].tolist(), operations[order].tolist()):
        sequences[m].append((job, operation))
    return sequences


def download_optimizizer_solutions(directory: pl.Path) -> None:
    """downloads the solution pages of https://optimizizer.com that are not in the directory yet."""
    directory.mkdir(parents=True, exist_ok=True)
    for page in ["Extra.php", "TA.php", "DMU.php"]:
        html = requests.get(f"{OPTIMIZIZER_URL}/{page}", timeout=60).text
        links = re.findall(r"solution\.php\?name=([^&]+)&amp;UB=(\d+)&amp;problemclass=(\w+)", html)
        for name, makespan, problem_class in sorted(set(links)):
            file = directory / f"{name}__{makespan}.html"
            if not file.exists():
                params = {"name": name, "UB": makespan, "problemclass": problem_class}
                file.write_text(requests.get(f"{OPTIMIZIZER_URL}/solution.php", params=params, timeout=60).text)
                time.sleep(0.25)


def parse_optimizizer_solution(html: str, instance: np.ndarray, makespan: int) -> np.ndarray:
    """
    parses a solution page of https://optimizizer.com. The i-th row contains the order of the jobs on the i-th machine.
    Some files lack a single number. It is added if this leads to the makespan stated on the website.
    """
    numbers = [int(n) for n in re.sub(r"<[^>]*>", " ", html.split("<hr />", 1)[1].split("<hr />")[0]).split()]
    n_jobs, n_machines = instance.shape[1:]
    if len(numbers) == n_jobs * n_machines - 1:
        candidates = [[*numbers[:i], job, *numbers[i:]] for i in range(len(numbers) + 1) for job in range(n_jobs)]
    else:
        candidates = [numbers]

    operations = np.argsort(instance[0], axis=1)  # operations[job, machine]
    for candidate in candidates:
        if len(candidate) != n_jobs * n_machines:
            continue
        sequences = np.array(candidate).reshape(n_machines, n_jobs)
        if not (np.sort(sequences, axis=1) == np.arange(n_jobs)).all():
            continue
        try:
            start_times = schedule(instance, [[(int(job), int(operations[job, machine])) for job in row]
                                              for machine, row in enumerate(sequences)])
        except ValueError:
            continue
        if evaluate_solution(instance, start_times) == makespan:
            return start_times
    raise ValueError("the file does not contain a solution with the stated makespan")


def parse_jsplib_solution(solution: str, instance: np.ndarray) -> np.ndarray:
    """parses a solution of JSPLib, for example 'm0 1 3 m1 0 2'. The operations are numbered consecutively."""
    operations = [(int(job), int(operation)) for job, operation in np.argwhere(instance[0] >= 0)]
    sequences = [[] for _ in range(int(instance[0].max()) + 1)]
    for part in solution.split("m")[1:]:
        machine, *indices = map(int, part.split())
        if indices:
            sequences[machine] = [operations[i] for i in indices]
    return schedule(instance, sequences)


def render_solution_file(name: str, start_times: np.ndarray, source: str) -> str:
    """renders the content of the python file of a single solution."""
    prefix = f"{name}_solution = np.array("
    array_str = np.array2string(start_times, separator=', ', prefix=prefix, threshold=sys.maxsize, max_line_width=120)
    return f"import numpy as np\n\n{prefix}{array_str})\n\n{name}_solution_source = {json.dumps(source)}\n"


def load_or_tools_solutions(resources_path: pl.Path) -> dict[str, np.ndarray]:
    """returns the start times of the solutions in 'resources/jsp_instances_solutions' that were computed with OR-Tools."""
    readme_path = resources_path / "README.md"
    readme = readme_path.read_text() if readme_path.exists() else ""
    solutions = {}
    for name in re.findall(rf"^\|(\w+)\|\d+\|\d+\|{re.escape(OR_TOOLS_SOURCE)}\|$", readme, re.MULTILINE):
        instance = load_instance(name)
        # operations of each job on each machine. A job can visit a machine several times
        remaining = {}
        for job, operation in np.argwhere(instance[0] >= 0).tolist():
            remaining.setdefault((int(instance[0][job, operation]), job), []).append(operation)
        lines = (resources_path / instance_family(name) / name / f"{name}_solution.txt").read_text().splitlines()
        solutions[name] = schedule(instance, [
            [(job, remaining[machine, job].pop(0)) for job in map(int, line.split())]
            for machine, line in enumerate(lines)
        ])
    return solutions


def find_solutions(bounds: dict, origins: dict, jsplib_path: pl.Path, optimizizer_path: pl.Path | None,
                   or_tools_solutions: dict[str, np.ndarray]) -> Iterator[tuple[str, np.ndarray, np.ndarray, int, str]]:
    """
    yields the best solution of each instance as tuple (name, instance, start times, makespan, source). If several sources
    have a solution with the same makespan, the order is Optimizizer, JSPLib, OR-Tools.
    """
    candidates = {name: [] for name in bounds}  # name -> [(makespan, priority, function that returns the start times, source)]

    for file in optimizizer_path.glob("*.html") if optimizizer_path else []:
        name, makespan = re.fullmatch(r"([a-z]+\d+).*__(\d+)", file.stem).groups()
        candidates[name.replace("abz0", "abz")].append((
            int(makespan), 0,
            lambda instance, f=file, m=int(makespan): parse_optimizizer_solution(f.read_text(), instance, m),
            f"Optimizizer, {OPTIMIZIZER_URL}"))

    names = {jsplib_name(name, origins.get(name)): name for name in bounds}
    for file in sorted(jsplib_path.joinpath("submissions").glob("issue_*.json")):
        submission = json.loads(file.read_text())
        if submission["library"] == "jobshop" and submission["instance"] in names:
            candidates[names[submission["instance"]]].append((
                int(submission["upper_bound"]), 1,
                lambda instance, f=file: parse_jsplib_solution(json.loads(f.read_text())["solution"], instance),
                f"JSPLib, https://jsplib.org, submission {submission['code']} (issue {submission['issue']})"))

    for name, start_times in or_tools_solutions.items():
        instance = load_instance(name)
        evaluate_solution(instance, start_times)
        start_times = schedule(instance, machine_sequences(instance, start_times))  # OR-Tools can leave gaps
        makespan = evaluate_solution(instance, start_times)
        candidates[name].append((makespan, 2, lambda instance, s=start_times: s, OR_TOOLS_SOURCE))

    for name in bounds:
        for makespan, _, get_start_times, source in sorted(candidates[name], key=lambda c: c[:2]):
            instance = load_instance(name)
            try:
                start_times = get_start_times(instance)
            except ValueError as e:
                log.warning(f"{name}: {e}")
                continue
            if evaluate_solution(instance, start_times) != makespan:
                raise ValueError(f"the makespan of the solution of '{name}' is not {makespan}")
            yield name, instance, start_times, makespan, source
            break


def write_package_solution(solutions_package_path: pl.Path, name: str, start_times: np.ndarray, source: str) -> None:
    """writes a solution to '<solutions package>/<family>/<name>.py'."""
    family_path = solutions_package_path / instance_family(name)
    family_path.mkdir(parents=True, exist_ok=True)
    family_path.joinpath("__init__.py").write_text(
        f'"""Solutions of JSP instances of the \'{family_path.name}\' family. Each module contains one solution."""\n')
    family_path.joinpath(f"{name}.py").write_text(render_solution_file(name, start_times, source))


def write_resource_solution(resources_path: pl.Path, name: str, instance: np.ndarray, start_times: np.ndarray,
                            makespan: int, source: str) -> None:
    """
    writes a solution to '<resources path>/<family>/<name>/'.

    '<name>_solution.txt' contains the order of the jobs on the machines, with one line per machine.
    '<name>_solution.py' contains the solution as dataframe for the package jsp-vis and plots it.
    """
    machines, processing_times = instance
    n_machines = getattr(instances, f"{name}_n_machines")
    solution_path = resources_path / instance_family(name) / name
    solution_path.mkdir(parents=True, exist_ok=True)

    jobs, operations = np.nonzero(machines >= 0)
    machine, start = machines[jobs, operations], start_times[jobs, operations]
    finish = start + processing_times[jobs, operations]
    sequences = machine_sequences(instance, start_times)
    sequences += [[] for _ in range(n_machines - len(sequences))]
    solution_path.joinpath(f"{name}_solution.txt").write_text(
        "\n".join(" ".join(str(job) for job, _ in sequence) for sequence in sequences) + "\n")

    if len(jobs) > MAX_DATAFRAME_OPERATIONS:
        return
    rows = "\n".join(
        f"    {{'Task': 'Job {j}', 'Start': {s}, 'Finish': {f}, 'Resource': 'Machine {m}'}},"
        for j, s, f, m in zip(jobs.tolist(), start.tolist(), finish.tolist(), machine.tolist())
    )
    solution_path.joinpath(f"{name}_solution.py").write_text(
        f"# solution of the instance '{name}' with a makespan of {makespan}\n"
        f"# source: {source}\n"
        f"import pandas as pd\n"
        f"from jsp_vis.console import gantt_chart_console\n\n"
        f"df = pd.DataFrame([\n{rows}\n])\n"
        f"num_of_machines = {n_machines}\n\n"
        f"if __name__ == '__main__':\n"
        f"    gantt_chart_console(df, num_of_machines)\n"
    )


RESOURCES_README = """# Solutions

This folder contains the best available solutions of the instances. All solutions were checked with
`jsp_instance_utils.solution_loader.evaluate_solution`. There is one folder per instance with these files:

- `<name>_solution.txt`: the order of the jobs on the machines. The i-th line contains the processing order of the jobs on
  the i-th machine. Jobs and machines are indexed starting from 0. If a job visits a machine several times, it is listed
  several times. The line of a machine without operations is empty. This is the format of the solutions of
  [Optimizizer](https://optimizizer.com). Starting each operation as early as possible yields the makespan.
- `<name>_solution.py`: the solution as pandas dataframe with the start and finish times. Running the file plots the gantt
  chart in the console. This file is missing for instances with more than {max_operations} operations because of its size.

|Instance|Makespan|Best known makespan|Source|
|:---|---:|---:|:---|
{rows}
"""


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("jsplib", type=pl.Path)
    parser.add_argument("--start-times", type=pl.Path)
    parser.add_argument("--optimizizer", type=pl.Path)
    args = parser.parse_args()

    project_path = pl.Path(__file__).resolve().parent.parent.parent
    details_path = project_path / "resources" / "jps_instance_details"
    package_path = project_path / "src" / "jsp_instance_utils" / "solutions"
    resources_path = project_path / "resources" / "jsp_instances_solutions"
    large_instances = json.loads((details_path / "scheduling_lab" / "large.json").read_text())

    or_tools_solutions = load_or_tools_solutions(resources_path)
    for file in args.start_times.glob("*.npy") if args.start_times else []:
        or_tools_solutions[file.stem] = np.load(file)
    if args.optimizizer:
        download_optimizizer_solutions(args.optimizizer)

    # outdated solutions must not remain
    for path in [package_path, resources_path]:
        if path.exists():
            shutil.rmtree(path)
        path.mkdir()
    package_path.joinpath("__init__.py").write_text(
        '"""\nBest known solutions of the JSP benchmark instances. Use :mod:`jsp_instance_utils.solution_loader` to load them.\n"""\n')
    bounds = json.loads((details_path / "bounds.json").read_text())["bounds"]
    rows = []
    for name, instance, start_times, makespan, source in find_solutions(
            bounds,
            origins={details["name"]: details["origin"] for details in large_instances},
            jsplib_path=args.jsplib,
            optimizizer_path=args.optimizizer,
            or_tools_solutions=or_tools_solutions,
    ):
        best_makespan = bounds[name]["upper_bound"]
        if makespan < best_makespan:
            raise ValueError(f"the solution of '{name}' is better than its bound. Run bounds_downloader.py first")
        rows.append(f"|{name}|{makespan}|{best_makespan}|{source}|")
        write_resource_solution(resources_path, name, instance, start_times, makespan, source)
        # the package only contains solutions with the best known makespan
        if makespan == best_makespan and (instance[0] >= 0).sum() <= MAX_OPERATIONS:
            write_package_solution(package_path, name, start_times, source)
    resources_path.joinpath("README.md").write_text(
        RESOURCES_README.format(max_operations=f"{MAX_DATAFRAME_OPERATIONS:,}", rows="\n".join(rows)))
