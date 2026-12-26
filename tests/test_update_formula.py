from __future__ import annotations

import importlib.util
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "update_formula.py"
SPEC = importlib.util.spec_from_file_location("update_formula", SCRIPT)
assert SPEC and SPEC.loader
update_formula = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = update_formula
SPEC.loader.exec_module(update_formula)


FORMULA = """class Brewlock < Formula
  desc "The missing lock file for Homebrew"
  homepage "https://github.com/ShipWorthyAI/brewlock"
  url "https://github.com/ShipWorthyAI/brewlock/releases/download/v0.4.0/brewlock-darwin-arm64.tar.gz"
  version "0.4.0"
  sha256 "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  license "MIT"

  on_macos do
    depends_on arch: :arm64
  end

  on_linux do
    depends_on arch: :x86_64

    on_intel do
      url "https://github.com/ShipWorthyAI/brewlock/releases/download/v0.4.0/brewlock-linux-x64.tar.gz"
      sha256 "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
    end
  end
end
"""

INSOMNIAC_FORMULA = """class Insomniac < Formula
  desc "macOS cursor blink utility to keep the machine awake"
  homepage "https://github.com/ShipWorthyAI/homebrew-tap"
  url "https://github.com/ShipWorthyAI/homebrew-tap/releases/download/insomniac-v0.0.0/insomniac-darwin-arm64.tar.gz"
  version "0.0.0"
  sha256 "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  license "MIT"

  depends_on arch: :arm64
  depends_on :macos

  def install
    bin.install "insomniac"
  end
end
"""


class UpdateFormulaTest(unittest.TestCase):
    def test_updates_brewlock_formula_from_release_assets(self) -> None:
        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            formula_dir = root / "Formula"
            formula_dir.mkdir()
            formula_path = formula_dir / "brewlock.rb"
            formula_path.write_text(FORMULA)

            os.chdir(root)
            try:
                with mock.patch.object(update_formula, "sha256", side_effect=["c" * 64, "d" * 64]):
                    update_formula.main(
                        [
                            "--formula",
                            "brewlock",
                            "--tag",
                            "v0.5.0",
                            "--repository",
                            "ShipWorthyAI/brewlock",
                            "--macos-artifact",
                            "brewlock-darwin-arm64.tar.gz",
                            "--linux-artifact",
                            "brewlock-linux-x64.tar.gz",
                        ],
                    )
                updated = formula_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertNotIn("  version ", updated)
        self.assertIn("releases/download/v0.5.0/brewlock-darwin-arm64.tar.gz", updated)
        self.assertIn("releases/download/v0.5.0/brewlock-linux-x64.tar.gz", updated)
        self.assertIn('sha256 "' + "c" * 64 + '"', updated)
        self.assertIn('sha256 "' + "d" * 64 + '"', updated)

    def test_updates_macos_only_formula_from_release_asset(self) -> None:
        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            formula_dir = root / "Formula"
            formula_dir.mkdir()
            formula_path = formula_dir / "insomniac.rb"
            formula_path.write_text(INSOMNIAC_FORMULA)

            os.chdir(root)
            try:
                with mock.patch.object(update_formula, "sha256", return_value="e" * 64) as checksum:
                    update_formula.main(
                        [
                            "--formula",
                            "insomniac",
                            "--tag",
                            "insomniac-v0.1.0",
                            "--version",
                            "0.1.0",
                            "--repository",
                            "ShipWorthyAI/homebrew-tap",
                            "--macos-artifact",
                            "insomniac-darwin-arm64.tar.gz",
                        ],
                    )
                updated = formula_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('version "0.1.0"', updated)
        self.assertIn("releases/download/insomniac-v0.1.0/insomniac-darwin-arm64.tar.gz", updated)
        self.assertIn('sha256 "' + "e" * 64 + '"', updated)
        checksum.assert_called_once()

    def test_updates_insomniac_formula_from_public_source_repo(self) -> None:
        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            formula_dir = root / "Formula"
            formula_dir.mkdir()
            formula_path = formula_dir / "insomniac.rb"
            formula_path.write_text(INSOMNIAC_FORMULA)

            os.chdir(root)
            try:
                with mock.patch.object(update_formula, "sha256", return_value="f" * 64) as checksum:
                    update_formula.main(
                        [
                            "--formula",
                            "insomniac",
                            "--tag",
                            "v0.1.0",
                            "--version",
                            "0.1.0",
                            "--repository",
                            "ShipWorthyAI/insomniac",
                            "--macos-artifact",
                            "insomniac-darwin-arm64.tar.gz",
                        ],
                    )
                updated = formula_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('homepage "https://github.com/ShipWorthyAI/insomniac"', updated)
        self.assertNotIn("  version ", updated)
        self.assertIn(
            '  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.1.0/insomniac-darwin-arm64.tar.gz"',
            updated,
        )
        self.assertIn('  sha256 "' + "f" * 64 + '"', updated)
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.1.0/insomniac-darwin-arm64.tar.gz"
        )

    def test_updates_anchor_formula_from_release_asset(self) -> None:
        original_cwd = os.getcwd()
        anchor_formula = (ROOT / "Formula" / "anchor.rb").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            formula_dir = root / "Formula"
            formula_dir.mkdir()
            formula_path = formula_dir / "anchor.rb"
            formula_path.write_text(anchor_formula)

            os.chdir(root)
            try:
                with mock.patch.object(update_formula, "sha256", return_value="1" * 64) as checksum:
                    update_formula.main(
                        [
                            "--formula",
                            "anchor",
                            "--tag",
                            "v0.2.0",
                            "--repository",
                            "ShipWorthyAI/anchor",
                            "--macos-artifact",
                            "anchor-darwin-arm64.tar.gz",
                        ],
                    )
                updated = formula_path.read_text()
            finally:
                os.chdir(original_cwd)

        self.assertIn('homepage "https://github.com/ShipWorthyAI/anchor"', updated)
        self.assertNotIn("  version ", updated)
        self.assertIn(
            '  url "https://github.com/ShipWorthyAI/anchor/releases/download/v0.2.0/anchor-darwin-arm64.tar.gz"',
            updated,
        )
        self.assertIn('  sha256 "' + "1" * 64 + '"', updated)
        self.assertNotIn("0" * 64, updated)
        checksum.assert_called_once_with(
            "https://github.com/ShipWorthyAI/anchor/releases/download/v0.2.0/anchor-darwin-arm64.tar.gz"
        )

    def test_updates_shiplog_formula_from_release_assets(self) -> None:
        original_cwd = os.getcwd()
        shiplog_formula = (ROOT / "Formula" / "shiplog.rb").read_text()
        checksums = ["2" * 64, "3" * 64]
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            formula_dir = root / "Formula"
            formula_dir.mkdir()
            formula_path = formula_dir / "shiplog.rb"
            formula_path.write_text(shiplog_formula)

            os.chdir(root)
            try:
                with mock.patch.object(update_formula, "sha256", side_effect=checksums):
                    update_formula.main(
                        [
                            "--formula",
                            "shiplog",
                            "--tag",
                            "v0.2.0",
                            "--repository",
                            "ShipWorthyAI/shiplog",
                            "--macos-artifact",
                            "shiplog-darwin-arm64.tar.gz",
                            "--linux-artifact",
                            "shiplog-linux-x64.tar.gz",
                        ],
                    )
                updated = formula_path.read_text()
            finally:
                os.chdir(original_cwd)

        release = "https://github.com/ShipWorthyAI/shiplog/releases/download/v0.2.0"
        self.assertIn(f'  url "{release}/shiplog-darwin-arm64.tar.gz"\n  sha256 "{checksums[0]}"', updated)
        self.assertIn(f'      url "{release}/shiplog-linux-x64.tar.gz"\n      sha256 "{checksums[1]}"', updated)
        self.assertNotIn("  version ", updated)

    def test_refuses_other_repositories(self) -> None:
        for repository in ("someone/anchor", "ShipWorthyAI-x/anchor", "ShipWorthyAI/../someone/anchor", "x/ShipWorthyAI/anchor"):
            with (
                self.subTest(repository),
                mock.patch.object(update_formula, "sha256") as checksum,
                mock.patch("sys.stderr"),
                self.assertRaises(SystemExit),
            ):
                update_formula.main(
                    [
                        "--formula",
                        "anchor",
                        "--tag",
                        "v0.3.0",
                        "--repository",
                        repository,
                        "--macos-artifact",
                        "anchor-darwin-arm64.tar.gz",
                    ],
                )
            checksum.assert_not_called()


if __name__ == "__main__":
    unittest.main()
