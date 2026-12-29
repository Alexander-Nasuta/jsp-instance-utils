"""
JSP benchmark instances, grouped into one subpackage per instance family with one module per instance.

Every instance can also be imported directly from this package, for example::

    from jsp_instance_utils.instances import ft06, ft06_makespan, ft06_makespan_is_optimal

These names are resolved on first access, so importing this package does not load all instances.
"""
import importlib

from jsp_instance_utils.instance_loader import _instance_modules

_SUFFIXES = ("", "_n_machines", "_makespan", "_makespan_is_optimal")


def __getattr__(attribute: str):
    if attribute == "__all__":
        return [f"{name}{suffix}" for name in _instance_modules() for suffix in _SUFFIXES]

    instance_name, separator, suffix = attribute.partition("_")
    if not attribute.startswith("__") and separator + suffix in _SUFFIXES and instance_name in _instance_modules():
        value = getattr(importlib.import_module(_instance_modules()[instance_name]), attribute)
        globals()[attribute] = value
        return value
    raise AttributeError(f"module '{__name__}' has no attribute '{attribute}'")


def __dir__():
    return sorted({*globals(), *__getattr__("__all__")})
