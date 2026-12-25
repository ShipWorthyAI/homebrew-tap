# typed: false
# frozen_string_literal: true

class Insomniac < Formula
  desc "macOS cursor blink utility to keep the machine awake"
  homepage "https://github.com/ShipWorthyAI/insomniac"
  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.1.1/insomniac-darwin-arm64.tar.gz"
  sha256 "152627e22ac3341d3fdbd914187e38e7b56a0f054bc11a61076402151167d51e"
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
