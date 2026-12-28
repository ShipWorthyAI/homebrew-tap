# typed: false
# frozen_string_literal: true

class Insomniac < Formula
  desc "macOS cursor blink utility to keep the machine awake"
  homepage "https://github.com/ShipWorthyAI/insomniac"
  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.2.1/insomniac-darwin-arm64.tar.gz"
  sha256 "b40b7e5a3a671346f0db9c8f42b96c86352451f72019018f8c9074839e7dc1da"
  license "MIT"

  depends_on arch: :arm64
  depends_on macos: :golden_gate

  def install
    bin.install "insomniac"
  end

  test do
    assert_match "insomniac - macOS cursor blink", shell_output("#{bin}/insomniac --help")
  end
end
