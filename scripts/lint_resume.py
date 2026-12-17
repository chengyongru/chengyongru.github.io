#!/usr/bin/env python3
"""Lint resume source files for prohibited punctuation and style constraints."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import re
import sys
from pathlib import Path
from typing import Iterable


DEFAULT_PUBLIC_RESUMES = (
    "site-content/resume-public.md",
    "site-content/resume-public-algo.md",
)
DEFAULT_PRIVATE_RESUMES = (
    "content/.resume/resume-agent.html",
    "content/.resume/resume-algo.html",
)

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
TIME_TAG_RE = re.compile(r"<time\b[^>]*>.*?</time>", re.IGNORECASE | re.DOTALL)
HTML_TAG_RE = re.compile(r"<[^>]+>")
HTML_ENTITY_RE = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]+);")

DASH_RE = re.compile(r"——|──|--|[—―]")
SEMICOLON_RE = re.compile(r"[；;]")


@dataclass(frozen=True)
class LintIssue:
    path: str
    line: int
    rule: str
    token: str
    message: str

    def format(self) -> str:
        return f"{self.path}:{self.line}: [{self.rule}] {self.message} ({self.token!r})"


class ResumeLintError(ValueError):
    def __init__(self, issues: list[LintIssue]) -> None:
        self.issues = issues
        details = "\n".join(issue.format() for issue in issues)
        super().__init__(f"Resume lint failed with {len(issues)} issue(s):\n{details}")


def _body_lines(text: str) -> list[tuple[int, str]]:
    """Return 1-based body lines after skipping YAML frontmatter."""
    raw = text.lstrip("\ufeff")
    lines = raw.splitlines()
    start_index = 0
    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                start_index = idx + 1
                break
    return [(idx + 1, lines[idx]) for idx in range(start_index, len(lines))]


def _strip_multiline_preserving_lines(text: str, pattern: re.Pattern[str]) -> str:
    return pattern.sub(lambda match: "\n" * match.group(0).count("\n"), text)


def lint_resume_text(text: str, label: str = "<memory>") -> list[LintIssue]:
    body_pairs = _body_lines(text)
    if not body_pairs:
        return []

    first_line_no = body_pairs[0][0]
    body_text = "\n".join(line for _, line in body_pairs)
    without_comments = _strip_multiline_preserving_lines(body_text, HTML_COMMENT_RE)
    without_time = _strip_multiline_preserving_lines(without_comments, TIME_TAG_RE)

    comment_free_lines = without_comments.split("\n")
    time_free_lines = without_time.split("\n")

    issues: list[LintIssue] = []
    for offset, (comment_free, time_free) in enumerate(zip(comment_free_lines, time_free_lines)):
        line_no = first_line_no + offset

        prose_for_dashes = HTML_ENTITY_RE.sub("", HTML_TAG_RE.sub("", time_free))
        for match in DASH_RE.finditer(prose_for_dashes):
            issues.append(
                LintIssue(
                    path=label,
                    line=line_no,
                    rule="no-dash",
                    token=match.group(0),
                    message="简历正文禁止使用破折号",
                )
            )

        prose_for_semicolons = HTML_ENTITY_RE.sub("", HTML_TAG_RE.sub("", comment_free))
        for match in SEMICOLON_RE.finditer(prose_for_semicolons):
            issues.append(
                LintIssue(
                    path=label,
                    line=line_no,
                    rule="no-semicolon",
                    token=match.group(0),
                    message="简历正文禁止使用分号",
                )
            )

    return issues


def lint_resume_file(path: Path, *, root: Path | None = None) -> list[LintIssue]:
    if root is not None:
        try:
            label = path.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            label = path.as_posix()
    else:
        label = path.as_posix()
    return lint_resume_text(path.read_text(encoding="utf-8"), label=label)


def lint_resume_files(paths: Iterable[Path], *, root: Path | None = None) -> list[LintIssue]:
    issues: list[LintIssue] = []
    for path in paths:
        issues.extend(lint_resume_file(path, root=root))
    return issues


def assert_valid_resumes(paths: Iterable[Path], *, root: Path | None = None) -> None:
    issues = lint_resume_files(paths, root=root)
    if issues:
        raise ResumeLintError(issues)


def default_resume_paths(root: Path, *, require_private: bool = False) -> list[Path]:
    paths: list[Path] = []
    for relative in DEFAULT_PUBLIC_RESUMES:
        path = root / relative
        if not path.is_file():
            raise FileNotFoundError(f"Public resume source not found: {path}")
        paths.append(path)
    for relative in DEFAULT_PRIVATE_RESUMES:
        path = root / relative
        if path.is_file():
            paths.append(path)
        elif require_private:
            raise FileNotFoundError(f"Private resume source not found: {path}")
    return paths


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        help="Optional resume files to lint (defaults to all public and available private resumes)",
    )
    parser.add_argument(
        "--require-private",
        action="store_true",
        help="Fail if private resume sources under content/.resume/ are missing",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    if args.paths:
        targets = [p if p.is_absolute() else root / p for p in args.paths]
    else:
        targets = default_resume_paths(root, require_private=args.require_private)

    issues = lint_resume_files(targets, root=root)
    if issues:
        for issue in issues:
            print(issue.format(), file=sys.stderr)
        return 1

    print(f"Resume lint passed ({len(targets)} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
