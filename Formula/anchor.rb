# typed: false
# frozen_string_literal: true

class Anchor < Formula
  desc "Window layout manager CLI for macOS"
  homepage "https://github.com/ShipWorthyAI/anchor"
  url "https://github.com/ShipWorthyAI/anchor/releases/download/v0.1.1/anchor-darwin-arm64.tar.gz"
  version "0.1.1"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"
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
