# ShipWorthyAI Homebrew Tap

Homebrew formulae and casks published by ShipWorthyAI.

## Install

### mise (Recommended — no Homebrew required)

Install formulae and casks directly via [mise](https://mise.jdx.dev/bootstrap/packages/brew.html):

```sh
mise bootstrap packages use -g brew:shipworthyai/tap/anchor
mise bootstrap packages use -g brew-cask:shipworthyai/tap/anchor
mise bootstrap packages use -g brew:shipworthyai/tap/backlog
mise bootstrap packages use -g brew:shipworthyai/tap/brewlock
mise bootstrap packages use -g brew:shipworthyai/tap/insomniac
mise bootstrap packages use -g brew-cask:shipworthyai/tap/insomniac
```

### Homebrew

```sh
brew tap shipworthyai/tap
brew install --formula shipworthyai/tap/anchor
brew install --cask shipworthyai/tap/anchor
brew install shipworthyai/tap/backlog
brew install brewlock
brew install --formula shipworthyai/tap/insomniac
brew install --cask shipworthyai/tap/insomniac
```

You can also install directly:

```sh
brew install --formula shipworthyai/tap/anchor
brew install --cask shipworthyai/tap/anchor
brew install shipworthyai/tap/backlog
brew install shipworthyai/tap/brewlock
brew install --formula shipworthyai/tap/insomniac
brew install --cask shipworthyai/tap/insomniac
```

## Migration From The Old Tap

`brewlock` previously lived in the source repository tap at
`shipworthyai/brewlock`. Move to this tap with:

```sh
brew untap shipworthyai/brewlock
brew tap shipworthyai/tap
brew reinstall brewlock
```

## Formula & Cask Updates

`anchor` releases dispatch `.github/workflows/update-formula.yml` and
`.github/workflows/update-cask.yml` in this tap to update `Formula/anchor.rb`
(Apple Silicon CLI binary) and `Casks/anchor.rb` (signed macOS Desktop App
`.dmg`).

`.github/workflows/update-formula.yml` updates `Formula/backlog.rb` from a
`backlog` release (Apple Silicon and x86-64 Linux CLI binaries). `backlog`
cannot be installed together with Homebrew's `backlog-md`, because both install
a program called `backlog`.

`brewlock` releases dispatch `.github/workflows/update-formula.yml` in this
tap. The workflow updates `Formula/brewlock.rb` from the release assets and
commits the formula change here.

`insomniac` releases dispatch `.github/workflows/update-formula.yml` and
`.github/workflows/update-cask.yml` in this tap from `ShipWorthyAI/insomniac`
to update `Formula/insomniac.rb` (Apple Silicon CLI binary) and
`Casks/insomniac.rb` (signed macOS Menubar App `.dmg`).
