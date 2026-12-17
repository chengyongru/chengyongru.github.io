#!/usr/bin/env python3
"""Build and encrypt the private Agent and Algorithm Chinese resumes."""

from __future__ import annotations

import argparse
import getpass
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import lint_resume


STATICRYPT_VERSION = "3.5.4"
RESUME_SALT = "9b3c805db46d1ae1a7c9eea5b3d3156b"


RESUME_VARIANTS = {
    "agent": {
        "staged": Path("resume-agent.md"),
        "rendered": Path("resume/index.html"),
        "destination": Path("static/resume/index.html"),
    },
    "algo": {
        "staged": Path("resume-algo.md"),
        "rendered": Path("resume/algo/index.html"),
        "destination": Path("static/resume/algo/index.html"),
    },
}


RESUME_ASSETS = (
    (
        re.compile(r"/assets/css/stylesheet\.[0-9a-f]+\.css"),
        "/resume-assets/stylesheet.css",
    ),
    (
        re.compile(r"/assets/js/search\.[0-9a-f]+\.js"),
        "/resume-assets/search.js",
    ),
    (
        re.compile(r"/js/quartz-graph\.min\.[0-9a-f]+\.js"),
        "/resume-assets/quartz-graph.js",
    ),
)

SUBRESOURCE_INTEGRITY = re.compile(r'\s+integrity="sha(?:256|384|512)-[^"]+"')


def run(command: list[str], *, cwd: Path, env: dict[str, str] | None = None) -> None:
    subprocess.run(command, cwd=cwd, env=env, check=True)


def resolve_npx() -> str:
    executable = "npx.cmd" if os.name == "nt" else "npx"
    resolved = shutil.which(executable)
    if not resolved:
        raise FileNotFoundError("npx is required to run StatiCrypt")
    return resolved


def read_password(environment_name: str) -> str:
    password = os.environ.get(environment_name)
    if password is None:
        password = getpass.getpass("Resume password: ")
    if not password:
        raise ValueError("Resume password cannot be empty")
    return password


def stage_resumes(content_dir: Path, sources: dict[str, Path]) -> None:
    """Keep plaintext sources outside the running server's content tree."""
    for variant_name, source in sources.items():
        staged = content_dir / RESUME_VARIANTS[variant_name]["staged"]
        staged.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, staged)


def stabilize_resume_assets(
    static_output: Path, rendered_site: Path, rendered_resume: Path
) -> None:
    """Ship the rendered resume's fingerprinted assets at stable public URLs."""
    html = rendered_resume.read_text(encoding="utf-8")

    for pattern, stable_url in RESUME_ASSETS:
        match = pattern.search(html)
        if match is None:
            raise ValueError(
                f"Rendered resume does not reference expected asset: {pattern.pattern}"
            )

        fingerprinted_url = match.group(0)
        source = rendered_site / fingerprinted_url.lstrip("/")
        if not source.is_file():
            raise FileNotFoundError(f"Rendered resume asset not found: {source}")

        destination = static_output / stable_url.lstrip("/")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        asset_version = hashlib.sha256(source.read_bytes()).hexdigest()[:12]
        html = html.replace(fingerprinted_url, f"{stable_url}?v={asset_version}")

    # The stable copies are normalized by Git on checkout, so their bytes may
    # differ across platforms even though their CSS or JavaScript is equivalent.
    html = SUBRESOURCE_INTEGRITY.sub("", html)
    rendered_resume.write_text(html, encoding="utf-8", newline="\n")


def encrypt_resume(
    root: Path,
    rendered_resume: Path,
    encrypted_directory: Path,
    template: Path,
    password: str,
) -> Path:
    environment = os.environ.copy()
    environment["STATICRYPT_PASSWORD"] = password
    run(
        [
            resolve_npx(),
            "--yes",
            f"staticrypt@{STATICRYPT_VERSION}",
            str(rendered_resume),
            "--directory",
            str(encrypted_directory),
            "--template",
            str(template),
            "--remember",
            "0",
            "--salt",
            RESUME_SALT,
            "--config",
            "false",
            "--short",
            "--template-title",
            "Resume",
            "--template-instructions",
            "Enter the password to continue.",
            "--template-placeholder",
            "Password",
            "--template-button",
            "Unlock",
            "--template-error",
            "Incorrect password. Try again.",
        ],
        cwd=root,
        env=environment,
    )
    encrypted_resume = encrypted_directory / "index.html"
    if not encrypted_resume.is_file():
        raise FileNotFoundError(f"StatiCrypt did not create {encrypted_resume}")
    return encrypted_resume


def add_preview_refresh(path: Path, script: str, version: str) -> None:
    html = path.read_text(encoding="utf-8")
    hook = (
        f'<meta name="resume-preview-version" content="{version}">\n'
        f"<script>{script}</script>\n"
    )
    path.write_text(html.replace("</head>", hook + "</head>", 1), encoding="utf-8")


def publish_file(source: Path, destination: Path) -> None:
    """Replace each served file atomically so Hugo never reads a partial write."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as pending:
        pending_path = Path(pending.name)
    try:
        shutil.copy2(source, pending_path)
        pending_path.replace(destination)
    finally:
        pending_path.unlink(missing_ok=True)


def build_resumes(
    root: Path, sources: dict[str, Path], password: str, *, preview: bool = False
) -> list[Path]:
    lint_resume.assert_valid_resumes(sources.values(), root=root)
    template = root / "scripts" / "staticrypt-resume-template.html"
    with tempfile.TemporaryDirectory(prefix="chengyongru-resume-") as temporary:
        temporary_root = Path(temporary)
        content_dir = temporary_root / "content"
        rendered_site = temporary_root / "site"
        static_output = temporary_root / "static"
        stage_resumes(content_dir, sources)
        hugo_environment = os.environ.copy()
        hugo_environment["HUGO_MINIFY_MINIFYOUTPUT"] = "false"
        hugo_environment["HUGO_RESOURCEDIR"] = str(temporary_root / "resources")
        run(
            [
                os.environ.get("HUGO_BIN", "hugo"),
                "--noBuildLock",
                "--baseURL", "/",
                "--contentDir", str(content_dir),
                "--cacheDir", str(temporary_root / "cache"),
                "--destination", str(rendered_site),
            ],
            cwd=root,
            env=hugo_environment,
        )

        preview_script = (
            (root / "scripts" / "resume-preview.js").read_text(encoding="utf-8")
            if preview else ""
        )
        version = uuid.uuid4().hex
        for variant_name, variant in RESUME_VARIANTS.items():
            rendered_resume = rendered_site / variant["rendered"]
            if not rendered_resume.is_file():
                raise FileNotFoundError(f"Hugo did not render {rendered_resume}")
            stabilize_resume_assets(static_output, rendered_site, rendered_resume)
            if preview:
                add_preview_refresh(rendered_resume, preview_script, version)
            encrypted_resume = encrypt_resume(
                root, rendered_resume, temporary_root / "encrypted" / variant_name,
                template, password,
            )
            if preview:
                add_preview_refresh(encrypted_resume, preview_script, version)
            staged_output = temporary_root / variant["destination"]
            staged_output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(encrypted_resume, staged_output)

        # Do not touch served assets or pages until both variants are encrypted.
        for staged_output in sorted(
            static_output.rglob("*"),
            key=lambda path: (path.relative_to(static_output).parts[0] == "resume", path.as_posix()),
        ):
            if staged_output.is_file():
                publish_file(staged_output, root / "static" / staged_output.relative_to(static_output))
    return [root / variant["destination"] for variant in RESUME_VARIANTS.values()]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-agent",
        type=Path,
        default=Path("content/.resume/resume-agent.html"),
        help="Private Agent Chinese HTML source",
    )
    parser.add_argument(
        "--source-algo",
        type=Path,
        default=Path("content/.resume/resume-algo.html"),
        help="Private Algorithm Chinese HTML source",
    )
    parser.add_argument(
        "--password-env",
        default="RESUME_PASSWORD",
        help="Environment variable containing the password; prompts when unset",
    )
    parser.add_argument(
        "--preview", action="store_true",
        help="Automatically reload encrypted resume pages on localhost after rebuilds",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(__file__).resolve().parents[1]
    sources = {
        "agent": args.source_agent if args.source_agent.is_absolute() else root / args.source_agent,
        "algo": args.source_algo if args.source_algo.is_absolute() else root / args.source_algo,
    }
    for source in sources.values():
        if not source.is_file():
            raise FileNotFoundError(f"Private resume source not found: {source}")

    destinations = build_resumes(
        root, sources, read_password(args.password_env), preview=args.preview
    )
    for destination in destinations:
        print(f"Encrypted resume: {destination.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
