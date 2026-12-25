# typed: false
# frozen_string_literal: true

class Backlog < Formula
  desc "Markdown-native issue tracker CLI"
  homepage "https://github.com/ShipWorthyAI/backlog"
  url "https://github.com/ShipWorthyAI/backlog/releases/download/v0.0.1/backlog-darwin-arm64.tar.gz"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"
  license "MIT"

  on_macos do
    depends_on arch: :arm64
    depends_on macos: :sequoia
  end

  on_linux do
    depends_on arch: :x86_64

    on_intel do
      url "https://github.com/ShipWorthyAI/backlog/releases/download/v0.0.1/backlog-linux-x64.tar.gz"
      sha256 "0000000000000000000000000000000000000000000000000000000000000000"
    end
  end

  conflicts_with "backlog-md", because: "both install a `backlog` binary"

  def install
    bin.install "backlog"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/backlog --version")

    system bin/"backlog", "init", "--defaults"
    system bin/"backlog", "task", "create", "Pack the crate"
    assert_match "TASK-1 - Pack the crate", shell_output("#{bin}/backlog task list --plain")
  end
end
