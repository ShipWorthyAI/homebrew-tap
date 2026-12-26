cask "insomniac" do
  version "0.2.0"
  sha256 "6fde74ae0b94e0231853ec1f0e792869ba68f937645b3005c9b1ac544692e1a4"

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
