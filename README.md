# ShipWorthyAI Homebrew Tap

Homebrew formulas published by ShipWorthyAI.

## Install

```sh
brew tap shipworthyai/tap
brew install anchor
brew install brewlock
brew install insomniac
```

You can also install directly:

```sh
brew install shipworthyai/tap/anchor
brew install shipworthyai/tap/brewlock
brew install shipworthyai/tap/insomniac
```

## Migration From The Old Tap

`brewlock` previously lived in the source repository tap at
`shipworthyai/brewlock`. Move to this tap with:

```sh
brew untap shipworthyai/brewlock
brew tap shipworthyai/tap
brew reinstall brewlock
```

## Formula Updates

`anchor` releases dispatch `.github/workflows/update-formula.yml` in this tap
to update `Formula/anchor.rb` for Apple Silicon macOS binaries.

`brewlock` releases dispatch `.github/workflows/update-formula.yml` in this
tap. The workflow updates `Formula/brewlock.rb` from the release assets and
commits the formula change here.

`insomniac` releases dispatch `.github/workflows/update-formula.yml` in this
tap from `ShipWorthyAI/insomniac` to update `Formula/insomniac.rb` for Apple
Silicon macOS binaries.
