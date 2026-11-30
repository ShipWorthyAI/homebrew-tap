cask "anchor" do
  version "0.2.1"
  sha256 "1e3cbab29bac22dcfe9f9ba0a6adcdad9f60436f9e010644520338247144023f"

  url "https://github.com/ShipWorthyAI/anchor/releases/download/v#{version}/Anchor-#{version}-darwin-arm64.dmg"
  name "Anchor"
  desc "Window layout manager"
  homepage "https://github.com/ShipWorthyAI/anchor"

  depends_on arch: :arm64
  depends_on macos: :ventura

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
