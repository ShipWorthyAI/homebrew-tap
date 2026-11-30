# typed: false
# frozen_string_literal: true

class Anchor < Formula
  desc "Window layout manager CLI for macOS"
  homepage "https://github.com/ShipWorthyAI/anchor"
  url "https://github.com/ShipWorthyAI/anchor/releases/download/v0.2.0/anchor-darwin-arm64.tar.gz"
  version "0.2.0"
  sha256 "76732e1b81c4122e35cf007f531f8eeab3cbfda396cc1c7bf3f316d70b561dd0"
  license "MIT"

  depends_on arch: :arm64
  depends_on :macos

  def install
    bin.install "anchor"
  end

  test do
    assert_match "Anchor your app window positions", shell_output("#{bin}/anchor --help")
  end
end
