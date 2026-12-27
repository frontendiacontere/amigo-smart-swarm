#!/usr/bin/env python3
"""PreToolUse guard for the swarm's sub-agents (.claude/agents/*.md).

Called as: agent-guard.py <role>. Reads the hook's JSON on stdin and exits 2, with the
reason on stderr, to refuse a call. It is a backstop for the Guardrails section of each
definition, not a sandbox: Bash can still write files in ways no pattern list catches.
"""
import json
import os
import re
import subprocess
import sys

role = sys.argv[1] if len(sys.argv) > 1 else ""
READ_ONLY = {"architect", "qa"}
# Where app code lives. Update this, and the agents that name it, when an ADR sets the layout.
APP_DIRS = ("apps/", "libs/", "packages/")
APP_ADRS = r"(apps|libs|packages)/.+/docs/adr/"
ORCHESTRATOR_FILES = ("ARCHITECTURE.md", "CLAUDE.md", "README.md")


def refuse(why):
    sys.stderr.write(
        f"Refused by the {role} guardrails: {why}. Do not try another way; "
        "say in your report what you needed and why.\n"
    )
    sys.exit(2)


if role not in READ_ONLY | {"designer", "developer", "devops", "orchestrator", "product"}:
    refuse("the guard was called with an unknown role")
try:
    event = json.load(sys.stdin)
except Exception:
    refuse("the guard could not read the call")
tool = event.get("tool_name", "")
args = event.get("tool_input") or {}

GIT = r"\bgit\s+(-C\s+\S+\s+)?"
PACKAGE_MANAGER = r"\b(npm|pnpm|yarn|bun|uv\s+pip|uv|pip3?)\s+"
RULES_FILES = r"\.claude/(agents|hooks|commands|skills|settings)"
CURL_WRITE = r"\bcurl\b.*(\s-X\s*(POST|PUT|PATCH|DELETE)|\s(-d|--data\S*|-F|--form\S*)\s)"

BASH_ALWAYS = [
    (GIT + r"push\b", "pushing is the orchestrator's, after the person says so"),
    (GIT + r"stash\b", "the stash is shared with every other session"),
    (GIT + r"reset\s+--hard\b", "it discards work"),
    (GIT + r"clean\b", "it deletes untracked work"),
    (GIT + r"worktree\s+(add|remove|prune)\b", "worktrees are the orchestrator's"),
    (GIT + r"branch\s+-[dD]\b", "it deletes a branch"),
    (r"--no-verify\b", "hooks are not skipped"),
    (r"\bgh\s+(pr|issue|release)\s+(create|comment|merge|review|edit|close|reopen|ready)\b",
     "nothing outward leaves an agent"),
    (r"\bgh\s+repo\s+(create|edit|delete|rename|archive)\b", "the repo's settings are the person's"),
    (r"\bgh\s+api\b.*(-X|--method)[\s=]*(POST|PUT|PATCH|DELETE)", "nothing outward leaves an agent"),
    (r"\bgh\s+(workflow|run)\s+(run|rerun|cancel)\b", "CI is not triggered from an agent"),
    # Add the chosen host's CLI here when an ADR names it.
    (r"\bkubectl\b|\bterraform\b|\bgcloud\b|\baws\s|\baz\s", "no live environment"),
    (r"\bsupabase\s+(link|db\s+push|functions\s+deploy|secrets|projects)\b", "no live environment"),
    (r"\bhelm\s+(install|upgrade|uninstall|rollback|delete)\b", "no live environment"),
    (r"\b(docker|podman)\s+push\b|" + PACKAGE_MANAGER + r"publish\b", "nothing is published by hand"),
    (r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|~|\$HOME)(\s|$)", "it deletes far too much"),
    (r"\bstate-save\b|--save-storage\b", "a login is never saved"),
    (RULES_FILES, "an agent does not touch its own rules from the shell"),
]
# What the orchestrator may do once the person approves, as the main session only: a
# sub-agent cannot ask them.
ORCHESTRATOR_MAY = (
    r"\bgit\s+(-C\s+\S+\s+)?(push|worktree\s+(add|remove|prune))\b(?!.*(--force|\s-f\b|--mirror|--delete))",
    r"\bgh\s+(pr|issue)\s+(create|comment|edit|ready)\b",
)
BASH_READ_ONLY = [
    (GIT + r"(commit|add|merge|rebase|cherry-pick|revert|checkout|switch|restore|apply|am)\b",
     "this role changes nothing in a checkout"),
    (PACKAGE_MANAGER + r"(install|i|ci|add|remove|uninstall|update|upgrade)\b", "this role installs nothing"),
]
BASH_BY_ROLE = {
    "developer": [
        (PACKAGE_MANAGER + r"(install\s+[^-\s&|;]|i\s+[^-\s&|;]|add|remove|uninstall|update|upgrade)",
         "a dependency is the devops-engineer's"),
    ],
    "designer": [
        (GIT + r"(commit|add|merge|rebase|checkout|switch|restore)\b",
         "the designer does not commit or move a checkout"),
    ],
    "product": [(r"\b(curl|wget)\b", "this role uses no network")],
}


def git_dirs(folder):
    """The checkout root and shared git directory of an existing folder, or (None, None)."""
    out = subprocess.run(
        ["git", "-C", folder, "rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir"],
        capture_output=True, text=True,
    )
    lines = out.stdout.splitlines()
    return tuple(map(os.path.realpath, lines)) if out.returncode == 0 and len(lines) == 2 else (None, None)


def path_in_project(path):
    """The path relative to its checkout, if that is this project or one of its worktrees."""
    folder = os.path.dirname(path)
    while not os.path.isdir(folder):
        folder = os.path.dirname(folder)
    root, shared = git_dirs(folder)
    project = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or os.getcwd()
    if root and shared == git_dirs(project)[1]:
        return os.path.relpath(path, root)
    return None


if tool == "Bash":
    command = args.get("command", "")
    rules = BASH_ALWAYS + BASH_BY_ROLE.get(role, [])
    if role in READ_ONLY | {"product"}:
        rules = rules + BASH_READ_ONLY
    checked = command
    if role == "orchestrator" and not event.get("agent_id"):
        for allowed in ORCHESTRATOR_MAY:
            checked = re.sub(allowed, "", checked)
    for pattern, why in rules:
        if re.search(pattern, checked):
            refuse(why)
    if re.search(CURL_WRITE, command) and not re.search(r"https?://(localhost|127\.0\.0\.1)", command):
        refuse("an agent sends nothing to an outside host")

elif tool in ("Edit", "Write", "NotebookEdit"):
    given = args.get("file_path") or args.get("notebook_path") or ""
    path = os.path.realpath(os.path.join(event.get("cwd") or os.getcwd(), given))
    if re.search(RULES_FILES, path):
        refuse("an agent does not change its own rules")
    if re.search(r"(^|/)\.env(\.(?!example$)|$)|\.pem$|id_rsa|credentials", path):
        refuse("that file holds secrets")
    relative = path_in_project(path)
    if relative is None:
        if not path.startswith(("/private/tmp/", "/tmp/")):
            refuse("that file is outside this project and the scratchpad")
    elif role in READ_ONLY:
        refuse("this role changes no file in the project")
    elif role == "developer" and re.match(APP_ADRS, relative):
        refuse("an ADR changes only when the person decides it")
    elif role == "developer" and not relative.startswith(APP_DIRS):
        refuse("a developer writes only under " + ", ".join(APP_DIRS))
    elif role == "orchestrator" and not (
        relative.startswith("docs/") or relative in ORCHESTRATOR_FILES or re.match(APP_ADRS, relative)
    ):
        refuse("the orchestrator writes only under docs/, an app's docs/adr/, and ARCHITECTURE.md, CLAUDE.md and README.md")
    elif role == "designer" and not relative.startswith("docs/ux/"):
        refuse("the designer writes only under docs/ux/")
    elif role == "product" and not (relative.startswith("docs/features/") or relative == "docs/GLOSSARY.md"):
        refuse("the product-manager writes only docs/features/ and docs/GLOSSARY.md")
    elif role == "devops" and relative.startswith(APP_DIRS):
        refuse("app code is not the devops-engineer's")
