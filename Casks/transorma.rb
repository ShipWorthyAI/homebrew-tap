cask "transorma" do
  version "0.0.1"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"

  url "https://github.com/ShipWorthyAI/transorma/releases/download/v#{version}/Transorma.dmg"
  name "Transorma"
  desc "Local-first email client with on-device AI"
  homepage "https://github.com/ShipWorthyAI/transorma"

  auto_updates true
  depends_on arch: :arm64
  depends_on macos: :golden_gate

  app "Transorma.app"

  zap trash: [
    "~/.transorma",
    "~/Library/Application Support/Transorma",
    "~/Library/Caches/com.transorma.ai",
    "~/Library/Caches/com.transorma.ai.ShipIt",
    "~/Library/HTTPStorages/com.transorma.ai",
    "~/Library/Preferences/com.transorma.ai.plist",
    "~/Library/Saved Application State/com.transorma.ai.savedState",
    "~/Library/WebKit/com.transorma.ai",
  ]
end
