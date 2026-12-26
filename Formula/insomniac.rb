# typed: false
# frozen_string_literal: true

class Insomniac < Formula
  desc "macOS cursor blink utility to keep the machine awake"
  homepage "https://github.com/ShipWorthyAI/insomniac"
  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.2.0/insomniac-darwin-arm64.tar.gz"
  sha256 "012a7e90c818a0b81f10755413c9a054f9fe9ac770688251426411ff64eda218"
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
