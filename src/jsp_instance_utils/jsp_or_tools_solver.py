import collections
import time
import logging

import numpy as np
import pandas as pd

from ortools.sat.python import cp_model

log = logging.getLogger(__name__)
log.setLevel(logging.INFO)


def solve_jsp(jsp_instance: np.ndarray, plot_results: bool = True, time_limit: float | None = None,
              num_workers: int | None = None) -> (float, str, pd.DataFrame, dict):
    """
    :param jsp_instance: the jsp instance to solve. The jsp instance is a numpy array with the following structure:
        np.array([
            [
                [0, 1, 2, 3],  # job 0

                [0, 2, 1, 3]  # job 1
            ],
            [
                [11, 3, 3, 12],  # task durations of job 0

                [5, 16, 7, 4]  # task durations of job 1
            ]
        ], dtype=np.int32)

        Jobs may have different numbers of operations and may visit a machine more than once. Missing operations are
        padded with -1 in both matrices and are ignored by the solver.

    :param plot_results: if True, the results will be plotted in a gantt chart to the console.

    :param time_limit: the maximum solving time in seconds. If the limit is reached, the best solution found so far is
             returned with the status "FEASIBLE". OR-tools can exceed the limit on some instances. By default, there is
             no limit.

    :param num_workers: the number of parallel search workers (threads), which limits the number of used cpu cores.
             By default, OR-tools uses all available cores.

    :return: the makespan, the status of the solver, the gantt chart as pandas dataframe and additional information form
             the solver (or-tools cp solver).

    :raises ValueError: if the instance, the time limit or the number of workers is invalid.
    :raises RuntimeError: if no solution was found, for example because the time limit was too short.
    """
    if time_limit is not None and not time_limit > 0:
        raise ValueError(f"time_limit must be greater than 0, but got {time_limit}")
    if num_workers is not None and num_workers < 1:
        raise ValueError(f"num_workers must be at least 1, but got {num_workers}")

    # Create the model.
    model = cp_model.CpModel()

    machine_order = jsp_instance[0]
    processing_times = jsp_instance[1]

    machines_count = machine_order.max() + 1  # first machine is indexed 0
    all_machines = range(machines_count)

    # missing operations of shorter jobs are padded with -1 in both matrices
    is_operation = machine_order >= 0
    if not np.array_equal(is_operation, processing_times >= 0):
        raise ValueError("invalid jsp instance. Padding (-1) must be at the same positions in the machine order and "
                         "the processing times.")

    # operations of each job as (machine, duration) tuples without padding
    jobs = [
        list(zip(job_machine_order[mask], job_processing_times[mask]))
        for job_machine_order, job_processing_times, mask in zip(machine_order, processing_times, is_operation)
    ]

    horizon = np.sum(processing_times[is_operation])

    # Named tuple to store information about created variables.
    task_type = collections.namedtuple('task_type', 'start end interval')
    # Named tuple to manipulate solution information.
    assigned_task_type = collections.namedtuple('assigned_task_type',
                                                'start job index duration')

    # Creates job intervals and add to the corresponding machine lists.
    all_tasks = {}
    machine_to_intervals = collections.defaultdict(list)

    for job_id, job in enumerate(jobs):
        for task_id, (machine, duration) in enumerate(job):
            suffix = f'_{job_id}_{task_id}'
            start_var = model.NewIntVar(0, horizon, 'start' + suffix)
            end_var = model.NewIntVar(0, horizon, 'end' + suffix)
            interval_var = model.NewIntervalVar(start_var, duration, end_var,
                                                'interval' + suffix)
            all_tasks[job_id, task_id] = task_type(
                start=start_var, end=end_var, interval=interval_var)
            machine_to_intervals[machine].append(interval_var)

    # Create and add disjunctive constraints.
    for machine in all_machines:
        model.AddNoOverlap(machine_to_intervals[machine])

    # Precedences inside a job.
    for job_id, job in enumerate(jobs):
        for task_id in range(len(job) - 1):
            model.Add(all_tasks[job_id, task_id +
                                        1].start >= all_tasks[job_id, task_id].end)

    # Makespan objective.
    obj_var = model.NewIntVar(0, horizon, 'makespan')
    model.AddMaxEquality(obj_var, [
        all_tasks[job_id, len(job) - 1].end
        for job_id, job in enumerate(jobs) if job
    ])

    model.Minimize(obj_var)

    # Solve model.
    start = time.perf_counter()
    solver = cp_model.CpSolver()

    if time_limit is not None:
        solver.parameters.max_time_in_seconds = time_limit
    if num_workers is not None:
        solver.parameters.num_workers = num_workers

    status = solver.Solve(model)
    end = time.perf_counter()

    solving_duration = end - start

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        status = "OPTIMAL" if status == cp_model.OPTIMAL else "FEASIBLE"

        log.info(f"{status} solution found.")

        # Create one list of assigned tasks per machine.
        assigned_jobs = []
        for job_id, job in enumerate(jobs):
            for task_id, (machine, duration) in enumerate(job):
                assigned_jobs.append({
                    'Task': f'Job {job_id}',
                    'Start': solver.Value(all_tasks[job_id, task_id].start),
                    'Finish': solver.Value(all_tasks[job_id, task_id].start) + duration,
                    'Resource': f'Machine {machine}'
                })

        df = pd.DataFrame(assigned_jobs)

        if plot_results:
            # generate colors for visualizer
            from jsp_vis.console import gantt_chart_console
            gantt_chart_console(df, n_machines=machines_count)

        makespan = solver.ObjectiveValue()

        log.info(f"or tools solving duration: {solving_duration:2f} sec")
        log.info(f'makespan: {makespan} ({status} solution)')
        # visualizer.render_gantt_in_window(df, colors=colors, wait=None)

        info = {
            "makespan": makespan,
            "solving_duration": solving_duration,
            "gantt_df": df,
            "or_tools_status": status,
            "or_tools_solving_duration": solving_duration,
            "or_tools_makespan": makespan
        }

        return makespan, status, df, info
    elif status == cp_model.UNKNOWN and time_limit is not None:
        raise RuntimeError(f"no solution found within the time limit of {time_limit} seconds.")
    else:
        log.info("could not solve jsp instance. Check if your instance is well defined.")
        raise RuntimeError("could not solve jsp instance. Check if your instance is well defined.")


if __name__ == '__main__':
    custom_jsp_instance = np.array([
        [
            [0, 1, 2, 3],  # job 0
            [0, 2, 1, 3]  # job 1
        ],
        [
            [11, 3, 3, 12],  # task durations of job 0
            [5, 16, 7, 4]  # task durations of job 1
        ]
    ], dtype=np.int32)

    makespan, status, *_ = solve_jsp(jsp_instance=custom_jsp_instance)
