"""The website's command reference lists the same commands and options as the CLI."""

import re
from pathlib import Path
from typing import Any

import typer

from tune_sort.cli import make_app
from tune_sort.tuning import INSTRUMENTS

PAGE = Path(__file__).parents[1] / "site/src/content/docs/reference/commands.md"


def command_options(commands: dict[str, Any]) -> dict[str, set[str]]:
    """Each command's long options, leaving out --help."""
    return {
        name: {
            opt
            for param in command.params
            for opt in (*param.opts, *param.secondary_opts)
            if opt.startswith("--") and opt != "--help"
        }
        for name, command in commands.items()
    }


def cli_root() -> Any:
    app = make_app(lambda: None, lambda instrument, names: [])  # type: ignore[arg-type,return-value]
    return typer.main.get_command(app)


def cli_options() -> dict[str, set[str]]:
    """Long options per command, with the instrument groups' commands listed once."""
    commands = dict(cli_root().commands)
    for instrument in INSTRUMENTS:
        commands.update(commands.pop(instrument).commands)
    return command_options(commands)


def page_sections() -> dict[str, str]:
    """The body of each `## ` section of the command reference page, by heading."""
    assert PAGE.is_file(), f"command reference page not found: {PAGE}"
    sections: dict[str, str] = {}
    # The text before the first heading documents no command.
    for section in re.split(r"^## ", PAGE.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]:
        heading, _, body = section.partition("\n")
        name = heading.strip()
        assert name not in sections, f"{PAGE.name} has two '## {name}' headings"
        sections[name] = body
    return sections


def documented_options() -> dict[str, set[str]]:
    """Long options in the table rows of each section."""
    documented = {}
    for name, body in page_sections().items():
        # Only the options table counts, so an example can't stand in for a missing row.
        rows = "\n".join(line for line in body.splitlines() if line.startswith("|"))
        documented[name] = set(re.findall(r"`(--[a-z][a-z-]*)`", rows))
    return documented


def test_bass_and_guitar_take_the_same_options():
    commands = cli_root().commands
    bass, guitar = (command_options(commands[i].commands) for i in ("bass", "guitar"))
    assert bass == guitar, "bass and guitar differ, so one section can't cover both"


def test_root_and_instrument_groups_take_no_options():
    root = cli_root()
    groups: dict[str, Any] = {
        "tune-sort": root,
        **{name: root.commands[name] for name in INSTRUMENTS},
    }
    extra = {name: opts for name, opts in command_options(groups).items() if opts}
    assert not extra, (
        f"group-level options aren't covered by {PAGE.name}; document them and extend "
        f"this test: {extra}"
    )


def test_every_command_is_documented():
    assert documented_options().keys() == cli_options().keys(), (
        f"each command needs exactly one '## <command>' section in {PAGE.name}"
    )


def test_documented_options_match_the_cli():
    documented = documented_options()
    actual = cli_options()
    assert documented == actual, (
        f"update {PAGE.name}: each command's section must name all of its options and no others"
    )


def test_sections_mention_only_real_options():
    actual = cli_options()
    unknown = {}
    for name, body in page_sections().items():
        # A letter must follow the dashes, so table rules like |---| don't count.
        mentioned = set(re.findall(r"--[a-z][a-z-]*", body))
        if extra := mentioned - actual.get(name, set()) - {"--help"}:
            unknown[name] = sorted(extra)
    assert not unknown, f"{PAGE.name} mentions options these commands don't have: {unknown}"
