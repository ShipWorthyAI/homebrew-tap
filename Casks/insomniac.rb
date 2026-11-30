cask "insomniac" do
  version "0.1.0"
  sha256 "8489ccbbcba6e14e5bad1b454b17a6c52ae40cfdde21da9eb1496c3e4aed49f5"

  url "https://github.com/ShipWorthyAI/insomniac/releases/download/v#{version}/Insomniac-#{version}-darwin-arm64.dmg"
  name "Insomniac"
  desc "Menu bar cursor-blink utility to prevent idle sleep"
  homepage "https://github.com/ShipWorthyAI/insomniac"

  depends_on arch: :arm64
  depends_on :macos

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
