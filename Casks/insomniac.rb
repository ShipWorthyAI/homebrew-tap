cask "insomniac" do
  version "0.2.1"
  sha256 "e0d15ac382db1514b9e4e04ff4c5697f9c87f967eeebe12f016d6dcfd3e68d8d"

  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v#{version}/Insomniac-#{version}-darwin-arm64.dmg"
  name "Insomniac"
  desc "Menu bar cursor-blink utility to prevent idle sleep"
  homepage "https://github.com/ShipWorthyAI/insomniac"

  depends_on arch: :arm64
  depends_on macos: :golden_gate

  app "Insomniac.app"

  zap trash: [
    "~/Library/Application Support/ai.shipworthy.insomniac",
    "~/Library/Application Support/insomniac",
    "~/Library/Caches/ai.shipworthy.insomniac",
    "~/Library/LaunchAgents/Insomniac.plist",
    "~/Library/Logs/ai.shipworthy.insomniac",
    "~/Library/Preferences/ai.shipworthy.insomniac.plist",
    "~/Library/Saved Application State/ai.shipworthy.insomniac.savedState",
  ]
end
