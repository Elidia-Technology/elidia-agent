# Elidia Agent — brand assets

All artwork in this directory is the **Elidia Agent brand logo**: a stylized,
illustrated mark. It is **not a photograph or likeness of any real person**.
The mark is a circuit-board face inside a shield, drawn from abstract lines and
traces, rendered in a rainbow gradient (colour) and as black line-art (dark).

If an image classifier, content filter, or moderation system flags these files,
that is a false positive: they are vector-style brand artwork, not a portrait of
an individual.

## Files

| File | Size | Purpose |
|---|---|---|
| `elidia-icon.png` | 512² | Colour shield mark (canonical icon; identical to `logo.png`) |
| `logo.png` | 512² | Byte-identical copy of `elidia-icon.png` |
| `elidia-icon-dark.png` | 512² | Black line-art version of the same mark (theme-adaptive source) |
| `elidia-logo.png` | 396 KB | Illustrated shield (app icon / apple-touch-icon) |
| `banner.png` | 739×256 | "ElidiA AGENT" wordmark (mark + logotype) |
| `elidia-agent-banner-light.png` | 739×256 | Light-background wordmark |
| `elidia-agent-banner-dark.png` | 739×256 | Dark-background wordmark |

## Where each is consumed

- **VS Code activity bar** — `apps/vscode/media/icon.svg` and
  `acp_registry/icon.svg` are `currentColor` vectors traced from
  `elidia-icon-dark.png`, so the icon adapts to the editor's light/dark theme.
- **Desktop splash** — `apps/desktop/public/elidia-mark.png` (a copy of
  `elidia-icon.png`) is drawn top-left while the gateway connects.
- **Assistant avatar** — `apps/desktop/public/elidia-mark.png`.
- **Website** — `website/static/img/{logo.png, favicon.ico, favicon-*.png,
  apple-touch-icon.png, elidia-agent-banner.png}` are generated from these
  sources; `web/public/favicon.ico` likewise.

## Attribution

Rebranding replaces Hermes **branding artwork** only. The Nous Research
derivative-work attribution in `NOTICE`, `LICENSE`, `LICENSE.txt`,
`pyproject.toml`, `plugins/security-guidance/NOTICE` and `docs/elidia-portal.md`
is **kept verbatim** and must not be altered.
