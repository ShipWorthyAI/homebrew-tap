cask "anchor" do
  version "0.3.0"
  sha256 "98a18af5f463aa63a949115c6acd426d06de59f263d12e5f7566ecf4b28cc148"

  url "https://github.com/ShipWorthyAI/anchor/releases/download/v#{version}/Anchor-#{version}-darwin-arm64.dmg"
  name "Anchor"
  desc "Window layout manager"
  homepage "https://github.com/ShipWorthyAI/anchor"

  depends_on arch: :arm64
  depends_on macos: :golden_gate

  app "Anchor.app"

  zap trash: [
    "~/Library/Application Support/ai.shipworthy.anchor",
    "~/Library/Application Support/com.shipworthy.anchor",
    "~/Library/Caches/ai.shipworthy.anchor",
    "~/Library/Caches/com.shipworthy.anchor",
    "~/Library/Logs/ai.shipworthy.anchor",
    "~/Library/Logs/com.shipworthy.anchor",
    "~/Library/Preferences/ai.shipworthy.anchor.plist",
    "~/Library/Preferences/com.shipworthy.anchor.plist",
    "~/Library/Saved Application State/ai.shipworthy.anchor.savedState",
    "~/Library/Saved Application State/com.shipworthy.anchor.savedState",
    "~/Library/WebKit/ai.shipworthy.anchor",
    "~/Library/WebKit/com.shipworthy.anchor",
  ]
end
