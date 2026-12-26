# typed: false
# frozen_string_literal: true

class Anchor < Formula
  desc "Window layout manager CLI for macOS"
  homepage "https://github.com/ShipWorthyAI/anchor"
  url "https://github.com/ShipWorthyAI/anchor/releases/download/v0.3.0/anchor-darwin-arm64.tar.gz"
  sha256 "8181b4ecc8caa46c1353d631375f7032cbb1e19dbbb36fb1725e5bf05c616ee9"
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
