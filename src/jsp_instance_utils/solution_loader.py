import functools
import importlib
import pkgutil

import numpy as np

from jsp_instance_utils.instance_loader import _instance_modules

_SOLUTIONS_PACKAGE = "jsp_instance_utils.solutions"


@functools.lru_cache(maxsize=None)
def _solution_modules() -> dict[str, str]:
    """maps the name of each instance with a solution to the module that contains the solution."""
    solutions_package = importlib.import_module(_SOLUTIONS_PACKAGE)
    modules = {}
    for family in pkgutil.iter_modules(solutions_package.__path__):
        if not family.ispkg:
            continue
        family_package = importlib.import_module(f"{_SOLUTIONS_PACKAGE}.{family.name}")
        for module in pkgutil.iter_modules(family_package.__path__):
            modules[module.name] = f"{_SOLUTIONS_PACKAGE}.{family.name}.{module.name}"
    return modules


def available_solutions() -> list[str]:
    """
    returns the names of all instances with a solution that can be loaded with :func:`load_solution`.

    :return:    sorted list of instance names, for example ``['abz5', 'abz6', ...]``
    """
    return sorted(_solution_modules())


def _load_attribute(name: str, suffix: str):
    modules = _solution_modules()
    if name not in modules:
        reason = "there is no solution for" if name in _instance_modules() else "unknown"
        raise ValueError(f"{reason} JSP instance '{name}'. See available_solutions().")
    return getattr(importlib.import_module(modules[name]), f"{name}{suffix}")


def load_solution(name: str) -> np.ndarray:
    """
    loads a solution of a JSP instance by the name of the instance. The makespan of the solution is the best known
    makespan of the instance (``<name>_makespan``).

    Example::

        from jsp_instance_utils.solution_loader import load_solution

        start_times = load_solution("ft06")

    :param name:        the name of the instance, for example ``"ft06"`` or ``"ta01"``
    :return:            the start times of the operations as numpy array of shape ``(n_jobs, max_operations)``. The
                        entries have the same order as the entries of the instance. Jobs with fewer operations than the
                        longest job are padded with -1.
    :raises ValueError: if there is no solution for the given name
    """
    return _load_attribute(name, "_solution")


def solution_source(name: str) -> str:
    """
    returns where the solution of an instance comes from.

    :param name:        the name of the instance
    :return:            the source of the solution
    :raises ValueError: if there is no solution for the given name
    """
    return _load_attribute(name, "_solution_source")


def evaluate_solution(jsp_instance: np.ndarray, start_times: np.ndarray) -> int:
    """
    checks that a solution is valid and returns its makespan. A solution is valid, if each operation starts after the
    previous operation of its job is finished and no machine processes two operations at the same time.

    :param jsp_instance:    the instance as numpy array of shape ``(2, n_jobs, max_operations)``
    :param start_times:     the start times of the operations as numpy array of shape ``(n_jobs, max_operations)``
    :return:                the makespan of the solution
    :raises ValueError:     if the solution is not valid
    """
    machines, processing_times = jsp_instance
    start_times = np.asarray(start_times)
    if start_times.shape != machines.shape:
        raise ValueError(f"expected start times of shape {machines.shape}, got {start_times.shape}")

    is_operation = machines >= 0
    if (start_times[is_operation] < 0).any():
        raise ValueError("start times must not be negative")
    finish_times = start_times + processing_times

    too_early = is_operation[:, 1:] & (start_times[:, 1:] < finish_times[:, :-1])
    if too_early.any():
        job, operation = np.argwhere(too_early)[0]
        raise ValueError(f"operation {operation + 1} of job {job} starts before the previous operation is finished")

    machine, start, finish = machines[is_operation], start_times[is_operation], finish_times[is_operation]
    order = np.lexsort((finish, start, machine))
    machine, start, finish = machine[order], start[order], finish[order]
    overlaps = (machine[1:] == machine[:-1]) & (start[1:] < finish[:-1])
    if overlaps.any():
        raise ValueError(f"machine {machine[1:][overlaps][0]} processes two operations at the same time")
    return int(finish.max())
