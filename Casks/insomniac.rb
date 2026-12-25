cask "insomniac" do
  version "0.1.1"
  sha256 "6a956281df3595cab58f080e3b77c606b04b8966fadbc691f81a87ebef762446"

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
