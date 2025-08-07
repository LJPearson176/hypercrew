# crewai/hooks.py

from enum import Enum

class HookType(Enum):
    BEFORE_TASK = "before_task"
    AFTER_TASK  = "after_task"

_registry = {HookType.BEFORE_TASK: [], HookType.AFTER_TASK: []}

def register_hook(hook_type, fn):
    _registry[hook_type].append(fn)

def run_hooks(hook_type, *args, **kwargs):
    for fn in _registry[hook_type]:
        fn(*args, **kwargs)