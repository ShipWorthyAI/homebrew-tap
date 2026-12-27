#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
# How to run:
# python3 .github/scripts/update_cask.py \
#   --cask anchor \
#   --tag v0.2.1 \
#   --repository ShipWorthyAI/anchor \
#   --artifact Anchor-0.2.1-darwin-arm64.dmg
from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import sys
import urllib.request
from dataclasses import dataclass
from typing import Final


USER_AGENT: Final = "shipworthyai-homebrew-tap-updater"


@dataclass(frozen=True, slots=True)
class CaskUpdate:
    cask: str
    tag: str
    repository: str
    artifact: str
    version_override: str | None

    @property
    def version(self) -> str:
        if self.version_override is not None:
            return self.version_override
        return self.tag[1:] if self.tag.startswith("v") else self.tag

    def asset_url(self) -> str:
        return f"https://github.com/{self.repository}/releases/download/{self.tag}/{self.artifact}"

    def template_url(self) -> str:
        version_pattern = rf"(?<![0-9.]){re.escape(self.version)}(?![0-9.])"
        tag_template = re.sub(version_pattern, "#{version}", self.tag)
        artifact_template = re.sub(version_pattern, "#{version}", self.artifact)
        return (
            f"https://github.com/{self.repository}/releases/download/"
            f"{tag_template}/{artifact_template}"
        )


class CaskShapeError(RuntimeError):
    pass


def own_repository(value: str) -> str:
    """Whoever can start the workflow must not be able to point users at someone else's files."""
    if re.fullmatch(r"ShipWorthyAI/[A-Za-z0-9._-]+", value) is None:
        raise argparse.ArgumentTypeError("only ShipWorthyAI repositories can be used")
    return value


def sha256(url: str) -> str:
    headers = {"User-Agent": USER_AGENT}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://github.com/"):
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(url, headers=headers)
    digest = hashlib.sha256()
    with urllib.request.urlopen(request) as response:
        while chunk := response.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def parse_args(argv: list[str]) -> CaskUpdate:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cask", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--version")
    parser.add_argument("--repository", required=True, type=own_repository)
    parser.add_argument("--artifact", required=True)
    args = parser.parse_args(argv)
    return CaskUpdate(
        cask=args.cask,
        tag=args.tag,
        repository=args.repository,
        artifact=args.artifact,
        version_override=args.version,
    )


def replace_once(text: str, pattern: str, replacement: str, description: str) -> str:
    matches = re.findall(pattern, text, flags=re.MULTILINE | re.DOTALL)
    if len(matches) != 1:
        raise CaskShapeError(f"expected exactly one {description}, found {len(matches)}")
    return re.sub(pattern, replacement, text, count=1, flags=re.MULTILINE | re.DOTALL)


def update_cask(text: str, update: CaskUpdate) -> str:
    download_url = update.asset_url()
    digest = sha256(download_url)
    text = replace_once(
        text,
        r'(?P<prefix>^\s*version\s+")[^"]+(?P<suffix>")',
        rf"\g<prefix>{update.version}\g<suffix>",
        "version",
    )
    text = replace_once(
        text,
        r'(?P<prefix>^\s*sha256\s+")[0-9a-f]+(?P<suffix>")',
        rf"\g<prefix>{digest}\g<suffix>",
        "sha256",
    )
    text = replace_once(
        text,
        r'(?P<prefix>^\s*url\s+")[^"]+(?P<suffix>")',
        rf"\g<prefix>{update.template_url()}\g<suffix>",
        "url",
    )
    text = replace_once(
        text,
        r'(?P<prefix>^\s*homepage\s+")[^"]+(?P<suffix>")',
        rf"\g<prefix>https://github.com/{update.repository}\g<suffix>",
        "homepage",
    )
    print(f"Cask: {digest}  {download_url}")
    return text


def main(argv: list[str]) -> int:
    update = parse_args(argv)
    path = pathlib.Path("Casks") / f"{update.cask}.rb"
    if not path.exists():
        raise CaskShapeError(f"{path} does not exist")

    path.write_text(update_cask(path.read_text(), update))
    print(f"updated {path} to {update.version}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
