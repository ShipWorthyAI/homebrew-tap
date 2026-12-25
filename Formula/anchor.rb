# typed: false
# frozen_string_literal: true

class Anchor < Formula
  desc "Window layout manager CLI for macOS"
  homepage "https://github.com/ShipWorthyAI/anchor"
  url "https://github.com/ShipWorthyAI/anchor/releases/download/v0.2.2/anchor-darwin-arm64.tar.gz"
  sha256 "5441c97e59236f66523a281091441145bae74a496683b66168f896191c48671b"
  license "MIT"

  depends_on arch: :arm64
  depends_on macos: :golden_gate

  def install
    bin.install "anchor"
  end

  test do
    assert_match "Anchor your app window positions", shell_output("#{bin}/anchor --help")
  end
end
