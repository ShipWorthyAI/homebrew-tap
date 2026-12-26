# typed: false
# frozen_string_literal: true

class Shiplog < Formula
  desc "Markdown-native issue tracker CLI"
  homepage "https://github.com/ShipWorthyAI/shiplog"
  url "https://github.com/ShipWorthyAI/shiplog/releases/download/v0.0.1/shiplog-darwin-arm64.tar.gz"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"
  license "MIT"

  on_macos do
    depends_on arch: :arm64
    depends_on macos: :sequoia
  end

  on_linux do
    depends_on arch: :x86_64

    on_intel do
      url "https://github.com/ShipWorthyAI/shiplog/releases/download/v0.0.1/shiplog-linux-x64.tar.gz"
      sha256 "0000000000000000000000000000000000000000000000000000000000000000"
    end
  end

  def install
    bin.install "shiplog"
    doc.install "THIRD-PARTY-NOTICES.md", "blood-licenses"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/shiplog --version")

    system bin/"shiplog", "init", "--defaults"
    system bin/"shiplog", "task", "create", "Pack the crate"
    assert_match "TASK-1 - Pack the crate", shell_output("#{bin}/shiplog task list --plain")
  end
end
