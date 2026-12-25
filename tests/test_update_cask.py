from __future__ import annotations

import importlib.util
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "update_cask.py"
SPEC = importlib.util.spec_from_file_location("update_cask", SCRIPT)
assert SPEC and SPEC.loader
update_cask = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = update_cask
SPEC.loader.exec_module(update_cask)


class UpdateCaskTest(unittest.TestCase):
    def test_updates_anchor_cask_from_release_asset(self) -> None:
        original_cwd = os.getcwd()
        anchor_cask = (ROOT / "Casks" / "anchor.rb").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            cask_dir = root / "Casks"
            cask_dir.mkdir()
            cask_path = cask_dir / "anchor.rb"
            cask_path.write_text(anchor_cask)

            os.chdir(root)
            try:
                with mock.patch.object(update_cask, "sha256", return_value="a" * 64) as checksum:
                    update_cask.main(
                        [
                            "--cask",
                            "anchor",
                            "--tag",
                            "v0.3.0",
                            "--repository",
                            "ShipWorthyAI/anchor",
                            "--artifact",
                            "Anchor-0.3.0-darwin-arm64.dmg",
                        ],
                    )
                updated = cask_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('version "0.3.0"', updated)
        self.assertIn('sha256 "' + "a" * 64 + '"', updated)
        self.assertIn(
            'url "https://github.com/ShipWorthyAI/anchor/releases/download/v#{version}/Anchor-#{version}-darwin-arm64.dmg"',
            updated,
        )
        self.assertIn('homepage "https://github.com/ShipWorthyAI/anchor"', updated)
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/anchor/releases/download/v0.3.0/Anchor-0.3.0-darwin-arm64.dmg"
        )

    def test_supports_prefixed_tag_with_version_override(self) -> None:
        original_cwd = os.getcwd()
        anchor_cask = (ROOT / "Casks" / "anchor.rb").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            cask_dir = root / "Casks"
            cask_dir.mkdir()
            cask_path = cask_dir / "anchor.rb"
            cask_path.write_text(anchor_cask)

            os.chdir(root)
            try:
                with mock.patch.object(update_cask, "sha256", return_value="b" * 64) as checksum:
                    update_cask.main(
                        [
                            "--cask",
                            "anchor",
                            "--tag",
                            "desktop-v1.2.3",
                            "--version",
                            "1.2.3",
                            "--repository",
                            "ShipWorthyAI/anchor",
                            "--artifact",
                            "Anchor-1.2.3-darwin-arm64.dmg",
                        ],
                    )
                updated = cask_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('version "1.2.3"', updated)
        self.assertIn(
            'url "https://github.com/ShipWorthyAI/anchor/releases/download/desktop-v#{version}/Anchor-#{version}-darwin-arm64.dmg"',
            updated,
        )
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/anchor/releases/download/desktop-v1.2.3/Anchor-1.2.3-darwin-arm64.dmg"
        )

    def test_updates_insomniac_cask_from_release_asset(self) -> None:
        original_cwd = os.getcwd()
        insomniac_cask = (ROOT / "Casks" / "insomniac.rb").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            cask_dir = root / "Casks"
            cask_dir.mkdir()
            cask_path = cask_dir / "insomniac.rb"
            cask_path.write_text(insomniac_cask)

            os.chdir(root)
            try:
                with mock.patch.object(update_cask, "sha256", return_value="c" * 64) as checksum:
                    update_cask.main(
                        [
                            "--cask",
                            "insomniac",
                            "--tag",
                            "v0.2.0",
                            "--version",
                            "0.2.0",
                            "--repository",
                            "ShipWorthyAI/insomniac",
                            "--artifact",
                            "Insomniac-0.2.0-darwin-arm64.dmg",
                        ],
                    )
                updated = cask_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('version "0.2.0"', updated)
        self.assertIn('sha256 "' + "c" * 64 + '"', updated)
        self.assertIn(
            'url "https://github.com/ShipWorthyAI/insomniac/releases/download/v#{version}/Insomniac-#{version}-darwin-arm64.dmg"',
            updated,
        )
        self.assertIn('homepage "https://github.com/ShipWorthyAI/insomniac"', updated)
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.2.0/Insomniac-0.2.0-darwin-arm64.dmg"
        )

    def test_updates_transorma_cask_from_release_asset(self) -> None:
        original_cwd = os.getcwd()
        transorma_cask = (ROOT / "Casks" / "transorma.rb").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            cask_dir = root / "Casks"
            cask_dir.mkdir()
            cask_path = cask_dir / "transorma.rb"
            cask_path.write_text(transorma_cask)

            os.chdir(root)
            try:
                with mock.patch.object(update_cask, "sha256", return_value="d" * 64) as checksum:
                    update_cask.main(
                        [
                            "--cask",
                            "transorma",
                            "--tag",
                            "v0.2.0",
                            "--repository",
                            "ShipWorthyAI/transorma",
                            "--artifact",
                            "Transorma.dmg",
                        ],
                    )
                updated = cask_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('version "0.2.0"', updated)
        self.assertIn('sha256 "' + "d" * 64 + '"', updated)
        self.assertIn(
            'url "https://github.com/ShipWorthyAI/transorma/releases/download/v#{version}/Transorma.dmg"',
            updated,
        )
        self.assertIn('homepage "https://github.com/ShipWorthyAI/transorma"', updated)
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/transorma/releases/download/v0.2.0/Transorma.dmg"
        )


if __name__ == "__main__":
    unittest.main()
