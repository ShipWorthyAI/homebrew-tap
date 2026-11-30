# typed: false
# frozen_string_literal: true

class Insomniac < Formula
  desc "macOS cursor blink utility to keep the machine awake"
  homepage "https://github.com/ShipWorthyAI/insomniac"
  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v0.1.0/insomniac-darwin-arm64.tar.gz"
  version "0.1.0"
  sha256 "633a99e109f88a891f77d62b9b56c519085b5bbddeaf575ca3f76690044c585a"
  license "MIT"

  depends_on arch: :arm64
  depends_on :macos

  def install
    bin.install "insomniac"
  end

  test do
    assert_match "insomniac - macOS cursor blink", shell_output("#{bin}/insomniac --help")
  end
end
