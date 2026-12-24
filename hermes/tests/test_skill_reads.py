"""The skill texts ask for the smallest read (#7689): no whole tree and no full `capabilities` answer."""
import json
import re
from pathlib import Path

import pytest

PLUGIN_DIR = Path(__file__).resolve().parents[1]
SKILLS = {path.parent.name: path.read_text(encoding="utf-8") for path in sorted((PLUGIN_DIR / "skills").glob("*/SKILL.md"))}
# The tools the hosted server serves. Not in the public copy of this plugin: the tool check runs in the ActVox repo only.
REGISTRY = PLUGIN_DIR.parents[1] / "apps/os/convex/lib/mcp/mcpTools.generated.ts"
PARTS = '`capabilities` with `sections` `["capabilities", "powers"]`'


def lines_with(text, needle):
    return [line for line in text.splitlines() if needle in line]


def flat(text):
    """The text on one line: a sentence may wrap in the file."""
    return re.sub(r"\s+", " ", text)


def test_the_main_skill_reads_narrowly_and_keeps_the_tree_for_an_inventory_or_a_setup():
    skill = SKILLS["actvox"]
    assert "## Read narrowly\n" in skill
    for narrow in ("`terms`", "`compact: true`", "`section`", '`row_view: "minimal"`', "`count_database_rows`",
                   "`list_workspace_changes`", "`search_workspace`"):
        assert narrow in skill, narrow
    # The two reading traps of the measured run of 2026-12-23 (#7689).
    assert "it takes a heading's text or section id, not the `blockId` of a match" in flat(skill)
    assert "read the labels once from the database: `get_artifact` with `kind: \"database\"`" in flat(skill)
    tree = [line for text in SKILLS.values() for line in lines_with(text, "`get_workspace_tree`")]
    assert len(tree) == 1
    assert "is for an inventory or a setup, not for a lookup" in tree[0]
    assert "if `paging.folder.hasMore` is true, call again with a larger `limit_per_root`" in flat(skill)


def test_no_skill_asks_for_the_full_capabilities_answer():
    for name, text in SKILLS.items():
        body = flat(text)
        calls = re.findall(r"(?:[Cc]all|`doctor` and|then|that) `capabilities`.{0,60}", body)
        assert calls, name
        for call in calls:
            assert PARTS in call, f"{name}: {call}"
    assert f"Before the first write, call {PARTS}" in flat(SKILLS["actvox"])
    assert "A read-only request does not need this call" in flat(SKILLS["actvox"])
    assert f"Before the first write to a page, a row or a file, call {PARTS}" in flat(SKILLS["actvox-inbox"])


def test_the_guide_is_read_before_a_change_only():
    guide = [line for text in SKILLS.values() for line in lines_with(text, "call `get_guide` with")]
    assert guide[0].startswith("3. Before the first create or change of")
    assert "A read-only request does not need a guide" in flat(SKILLS["actvox"])


def test_a_timed_wake_checks_the_inbox_first_and_stops_when_nothing_changed():
    inbox = flat(SKILLS["actvox-inbox"])
    assert "In a cron run, start with `check_inbox`, not with `doctor`, `capabilities` or `get_guide`" in inbox
    assert "Call `check_inbox` once for each `workspaceId` in the context" in inbox
    assert "pass the `inboxEtag` of your last check as `if_none_match`" in inbox
    assert "If it comes without `nextCursor` or `hasMore`, and your last run finished every item, reply exactly `[SILENT]` and stop. Read nothing else" in inbox
    # An unchanged inbox can still hold open work: the short answer has counts and no items.
    assert "If your last run left an item open, or you do not know, call `check_inbox` again without `if_none_match`" in inbox


def test_a_whiteboard_thread_is_read_without_the_arguments_its_route_refuses():
    inbox = flat(SKILLS["actvox-inbox"])
    assert "For a whiteboard, send `whiteboard_id` and leave out both: it refuses them" in inbox


def test_the_skills_name_only_tools_and_arguments_the_hosted_server_serves():
    if not REGISTRY.exists():
        pytest.skip("the tool registry is only in the ActVox repo")
    source = REGISTRY.read_text(encoding="utf-8")
    tools = {t["name"]: set(t["inputSchema"].get("properties", {})) for t in registry_tools(source)}
    served = set(tools) | {argument for arguments in tools.values() for argument in arguments}
    not_served = {"brief_required", "stale_fence", "target_unavailable", "target_unreadable", "changes_requested"}
    for name, text in SKILLS.items():
        named = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)(?:: [^`]+)?`", text)) - not_served
        assert named <= served, f"{name}: {sorted(named - served)}"
    read_section = SKILLS["actvox"].split("## Read narrowly\n")[1].split("\n## ")[0]
    on_the_bullet = {
        "- **You know the page:**": ("get_artifact", {"compact", "terms", "view", "section", "headings_only"}),
        "- **You do not know the page:**": ("search_workspace", {"kinds", "limit", "tags", "updated_since"}),
        "- **A status, an owner, a list:**": ("list_database_rows", {"q", "filters", "fields", "row_view"}),
        "- **What changed:**": ("list_workspace_changes", {"since", "view"}),
    }
    for bullet, (tool, arguments) in on_the_bullet.items():
        block = flat(read_section.split(bullet)[1].split("\n- ")[0])
        assert f"`{tool}`" in block and arguments <= tools[tool], bullet
        for argument in arguments:
            assert re.search(rf"`{argument}(?:: [^`]+)?`", block), f"{bullet} {argument}"
    assert {"if_none_match", "workspace_id", "assignments_cursor", "mentions_after", "mentions_before"} <= tools["check_inbox"]
    assert {"thread_id", "reply_limit"} <= tools["list_comments"]
    assert "sections" in tools["capabilities"]


def registry_tools(source):
    """The `tools` list of the generated registry, which is one JSON object in a TypeScript file."""
    start = source.index("{", source.index("export const MCP_TOOLS"))
    return json.JSONDecoder().raw_decode(source, start)[0]["tools"]
