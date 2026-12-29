import pathlib as pl
import re
import runpy

import numpy as np
import pytest

from jsp_instance_utils import instances
from jsp_instance_utils.instance_loader import load_instance
from jsp_instance_utils.solution_loader import evaluate_solution

SOLUTIONS_PATH = pl.Path(__file__).parent.parent / "resources" / "jsp_instances_solutions"

# name -> (makespan, best known makespan)
MAKESPANS = {
    name: (int(makespan), int(best_makespan))
    for name, makespan, best_makespan in re.findall(r"^\|(\w+\d+)\|(\d+)\|(\d+)\|", (SOLUTIONS_PATH / "README.md").read_text(), re.M)
}
PYTHON_FILES = sorted(SOLUTIONS_PATH.glob("*/*/*_solution.py"))


def test_every_listed_instance_has_a_folder():
    assert set(MAKESPANS) == {p.name for p in SOLUTIONS_PATH.glob("*/*") if p.is_dir()}
    for folder in SOLUTIONS_PATH.glob("*/*"):
        assert folder.name.rstrip("0123456789") == folder.parent.name
        assert (folder / f"{folder.name}_solution.txt").exists()


@pytest.mark.parametrize("name", MAKESPANS)
def test_listed_makespans(name):
    makespan, best_makespan = MAKESPANS[name]
    assert makespan >= best_makespan
    assert best_makespan == int(_last_lines(name)[0].split(" = ")[1])


def _last_lines(name: str) -> list[str]:
    # read the end of the file, because loading all large instances takes too long
    file = pl.Path(instances.__path__[0]) / name.rstrip("0123456789") / f"{name}.py"
    return file.read_text().splitlines()[-2:]


@pytest.mark.parametrize("file", PYTHON_FILES, ids=lambda p: p.parent.name)
def test_solution_files(file):
    name = file.parent.name
    machines, processing_times = load_instance(name)
    solution = runpy.run_path(str(file))
    df = solution["df"]
    assert solution["num_of_machines"] == getattr(instances, f"{name}_n_machines")

    # the rows of the dataframe have the same order as the operations of the instance
    is_operation = machines >= 0
    assert df["Task"].tolist() == [f"Job {job}" for job in np.nonzero(is_operation)[0]]
    assert df["Resource"].tolist() == [f"Machine {machine}" for machine in machines[is_operation]]
    assert (df["Finish"] - df["Start"]).tolist() == processing_times[is_operation].tolist()

    start_times = np.full(machines.shape, -1)
    start_times[is_operation] = df["Start"]
    assert evaluate_solution(np.array([machines, processing_times]), start_times) == MAKESPANS[name][0]

    # the .txt file contains the order of the jobs on the machines, which is sufficient to calculate the start times
    lines = file.with_suffix(".txt").read_text().splitlines()
    assert len(lines) == solution["num_of_machines"]
    sequences = [[int(job) for job in line.split()] for line in lines]
    assert np.array_equal(_start_as_early_as_possible(machines, processing_times, sequences), start_times)


def _start_as_early_as_possible(machines, processing_times, sequences) -> np.ndarray:
    start_times = np.full(machines.shape, -1)
    machines, processing_times = machines.tolist(), processing_times.tolist()
    next_operation, job_time = [0] * len(machines), [0] * len(machines)
    next_position, machine_time = [0] * len(sequences), [0] * len(sequences)
    progress = True
    while progress:
        progress = False
        for machine, sequence in enumerate(sequences):
            while next_position[machine] < len(sequence):
                job = sequence[next_position[machine]]
                operation = next_operation[job]
                if operation == len(machines[job]) or machines[job][operation] != machine:
                    break
                start_times[job, operation] = max(job_time[job], machine_time[machine])
                job_time[job] = machine_time[machine] = start_times[job, operation] + processing_times[job][operation]
                next_operation[job] += 1
                next_position[machine] += 1
                progress = True
    return start_times
