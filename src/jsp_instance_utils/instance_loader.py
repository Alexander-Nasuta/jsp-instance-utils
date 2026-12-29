import difflib
import functools
import importlib
import pkgutil

import numpy as np

_INSTANCES_PACKAGE = "jsp_instance_utils.instances"


@functools.lru_cache(maxsize=None)
def _instance_modules() -> dict[str, str]:
    """
    maps the name of each instance to the module that contains it. The modules are discovered by listing the family
    packages, so new instances and families do not need to be registered. No instance is imported here.
    """
    instances_package = importlib.import_module(_INSTANCES_PACKAGE)
    modules = {}
    for family in pkgutil.iter_modules(instances_package.__path__):
        if not family.ispkg:
            continue
        family_package = importlib.import_module(f"{_INSTANCES_PACKAGE}.{family.name}")
        for module in pkgutil.iter_modules(family_package.__path__):
            modules[module.name] = f"{_INSTANCES_PACKAGE}.{family.name}.{module.name}"
    return modules


def available_instances() -> list[str]:
    """
    returns the names of all instances that can be loaded with :func:`load_instance`.

    :return:    sorted list of instance names, for example ``['abz5', 'abz6', ...]``
    """
    return sorted(_instance_modules())


def load_instance(name: str) -> np.ndarray:
    """
    loads a JSP instance by its name. Only the requested instance is imported.

    Example::

        from jsp_instance_utils.instance_loader import load_instance

        ft06 = load_instance("ft06")

    :param name:        the name of the instance, for example ``"ft06"`` or ``"ta01"``
    :return:            the instance as numpy array of shape ``(2, n_jobs, max_operations)``. Jobs with fewer
                        operations than the longest job are padded with -1.
    :raises ValueError: if there is no instance with the given name
    """
    modules = _instance_modules()
    if name not in modules:
        suggestions = difflib.get_close_matches(str(name), modules, n=3)
        hint = f" Did you mean one of {suggestions}?" if suggestions else ""
        raise ValueError(f"unknown JSP instance '{name}'.{hint}")
    return getattr(importlib.import_module(modules[name]), name)
