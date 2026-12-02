# Publish the prepared library as a public GitHub repository

Target repository name: `assets-library-and-reference-style`.

The library is published at https://github.com/gdboy8777-source/assets-library-and-reference-style . These instructions are retained for restoring the archive or publishing an owner-authorized fork; do not create a duplicate of the existing repository. Publishing requires the owner's authenticated GitHub session. Never paste a token into chat or commit credentials.

## From the release ZIP

Extract the archive and enter its top-level folder. If Git history is absent:

```bash
git init -b main
git add .
git commit -m "Establish reusable V4 asset and animation baseline"
git tag v1.0.0-baseline
```

Install GitHub CLI locally, authenticate securely, then create and push:

```bash
gh auth login
gh repo create assets-library-and-reference-style --public --source=. --remote=origin --push --description "Reusable SVG characters, expressions, animation references and flat visual-style baseline"
git push origin v1.0.0-baseline
```

If a GitHub repo already exists, do not create a duplicate. Add its actual clone URL as the remote and push `main` and the tag after verifying the target.

## From the companion Git bundle

```bash
git clone assets-library-and-reference-style.bundle assets-library-and-reference-style
cd assets-library-and-reference-style
```

A cloned bundle can retain a local-file `origin`. Remove that local-only remote with `git remote remove origin` before using the CLI create command above.

## Verification

```bash
gh repo view --json nameWithOwner,isPrivate,url
git ls-remote --heads --tags origin
```

`isPrivate` must be `false`. Confirm README, PDFs, SVGs, animation source and the MP4 are browsable. The owner may decide on an explicit reuse license later; public visibility alone is not a license grant.
