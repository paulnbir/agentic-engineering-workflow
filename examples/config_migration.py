"""Public excerpt of Guardrails v6.0.1: pure TOML transformation only.

No filesystem operations and no installer. Historical fingerprints are omitted.
Requires Python 3.11+.
"""
import copy
import re
import tomllib

LEGACY = {'roles': {'primary_astra': [], 'explorer_luna': [], 'primary_sol': [], 'routine_luna': [], 'reviewer_sol': [], 'architect_astra': [], 'architect_sol': [], 'evidence_luna': [], 'scoped_terra': []}}

def parse(text: str) -> dict:
    return tomllib.loads(text)

HEADER = re.compile(r"^\s*(\[\[.*?\]\]|\[.*?\])\s*(?:#.*)?$")

def blocks(text: str):
    result = [("", [])]
    for line in text.splitlines(keepends=True):
        m = HEADER.fullmatch(line.rstrip("\r\n"))
        if m:
            result.append((m.group(1), [line]))
        else:
            result[-1][1].append(line)
    return result

def update_config(old: str, keep_model=False, owned_roles=None) -> str:
    owned_roles = owned_roles or {}
    before = parse(old)
    expected = copy.deepcopy(before)
    ea = expected.setdefault("agents", {})
    if not isinstance(ea, dict):
        raise ValueError("agents is not a TOML table")
    edits = {
        "": {"model_verbosity": None, "service_tier": None},
        "[agents]": {"enabled": "false", "max_concurrent_threads_per_session": "1",
                     "max_threads": None, "default_subagent_model": None,
                     "default_subagent_reasoning_effort": None},
        "[features]": {"multi_agent": None, "multi_agent_v2": None},
    }
    if not keep_model:
        edits[""].update(model='"gpt-6.2-sol"',model_reasoning_effort='"medium"')
    remove = set()
    for name in LEGACY["roles"]:
        if name not in ea:
            continue
        registration = ea[name]
        # Old installer sometimes registered a relative standalone file;
        # never delete role registrations pointing elsewhere.
        if not isinstance(registration, dict) or registration.get("config_file") not in (
            f"./agents/{name}.toml", f"agents/{name}.toml"
        ) or set(registration) - {"description", "config_file"}:
            raise ValueError(f"Custom registration agents.{name} differs from old package; inspect manually.")
        if name not in owned_roles or ("description" in registration
                and registration["description"] != owned_roles[name]):
            raise ValueError(f"Unverified registration agents.{name}; no files changed. Inspect manually.")
        del ea[name]
        remove.add(f"[agents.{name}]")
    ef = expected.get("features")
    if ef is not None and not isinstance(ef, dict):
        raise ValueError("features is not a TOML table")
    if ef is not None and isinstance(ef.get("multi_agent_v2"), dict):
        if set(ef["multi_agent_v2"]) - {"enabled","max_concurrent_threads_per_session"}:
            raise ValueError("Unrecognized nested features.multi_agent_v2 configuration")
        remove.add("[features.multi_agent_v2]")
    for table, changes in edits.items():
        if table == "[features]" and ef is None:
            continue
        target = expected if table == "" else ea if table == "[agents]" else ef
        for k,v in changes.items():
            if v is None: target.pop(k,None)
            else: target[k] = parse(f"{k} = {v}")[k]
    out = []
    seen = set()
    for name, lines in blocks(old):
        canonical = name
        # Allow whitespace around simple bare table names.
        if name.startswith("[") and not name.startswith("[["):
            canonical = "[" + name[1:-1].strip() + "]"
        if canonical in remove:
            continue
        if canonical not in edits:
            out.extend(lines)
            continue
        if canonical in seen:
            raise ValueError(f"Duplicate target table {canonical}")
        seen.add(canonical)
        changes = edits[canonical]
        remaining = dict(changes)
        for line in lines:
            m = re.match(r"^\s*([A-Za-z0-9_-]+)\s*=",line)
            if m and m.group(1) in changes:
                key = m.group(1)
                if key not in remaining:
                    raise ValueError(f"Duplicate target setting {canonical}.{key}")
                value = remaining.pop(key)
                if value is not None:
                    out.append(f"{key} = {value}\n")
            else:
                out.append(line)
        adds = [f"{k} = {v}\n" for k,v in remaining.items() if v is not None]
        if adds:
            if out and not out[-1].endswith("\n"): out.append("\n")
            out.extend(adds)
    if "[agents]" not in seen:
        if out and not out[-1].endswith("\n"): out.append("\n")
        out.extend(["\n[agents]\n","enabled = false\n","max_concurrent_threads_per_session = 1\n"])
    new = "".join(out)
    # Implicit table [features] might disappear when its only nested table is removed.
    if expected.get("features") == {} and "features" not in parse(new):
        expected.pop("features")
    if parse(new) != expected:
        raise ValueError("TOML layout requires manual merge (no unrelated configuration may change).")
    return new

