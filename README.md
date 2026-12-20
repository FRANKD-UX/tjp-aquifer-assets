# TJP Aquifer — Website 007 asset kit

Concept A: Pure by Nature / More Than Water — evolved into a cinematic, motion-led fluid experience. Approved single-bottle North Star.
Assets only; there is no website or application in this repository.

## Files

- `assets/hero/hero-bottle.png`: isolated single unbranded faceted bottle with dark navy cap. No volume or packaging claim.
- `assets/hero/hero-splash.png`: isolated water splash.
- `assets/hero/hero-droplets.png`: suspended droplets.
- `assets/hero/hero-rock.png`: wet stone pedestal.
- `assets/hero/hero-reflection.png`: isolated water reflection.
- All five cutouts also have alpha-preserving, smaller WebP variants for the web.
- `assets/hero/hero-background.webp`: dark navy copy-safe backdrop.
- `assets/hero/water-surface.webp`: photographic water transition.
- `assets/pillars/`: four independent editorial images — water, systems, startup and learning.
- `assets/transitions/`: two responsive hand-authored SVG separators.
- `assets/branding/provisional-droplet.svg`: concept mark, not official branding.

See [composition guidance](docs/COMPOSITION.md), [generation prompts](docs/GENERATION-PROMPTS.md) and [asset manifest](docs/asset-manifest.json) for exact file sizes, dimensions, hashes and alpha statistics.

## Provenance and publication gates

Raster images generated individually with built-in image generation on 18 December 2026 using Frank's approved North Star as visual reference. On 20 December 2026 the hero bottle and water-pillar cover were regenerated using the user's unbranded angular-bottle reference as art direction; the reference itself is not distributed. No photos from TikTok, press or Instagram were copied; these are illustrative assets, not photos of actual company products, installations or founder. The unbranded bottle is an illustrative product concept, not verified TJP packaging. The optional droplet SVG is a provisional concept mark, not an official logo; do not apply it to the bottle. Client-approved product photography and branding are required before representing actual stock. The learning image is generic, not the actual ebook cover. Do not imply certification, guaranteed safety, provenance, specific equipment specifications or profit guarantees from visuals.

The PNG masters preserve original generation alpha; WebP derivatives are reduced-size, optimized exports. Use the WebPs in website implementation by default. The separate PNG layers are useful for design and compositing. All layer transparency was checked numerically. Subtle partially transparent edge pixels are expected; check final backgrounds when compositing.

Owner approved public repository visibility on 20 December 2026. Public access does not grant a third-party trademark or brand license. No website implementation, site deployment or client outreach was performed.

## Clone

```bash
mkdir -p ~/RiderProjects
cd ~/RiderProjects
git clone https://github.com/FRANKD-UX/tjp-aquifer-assets.git
cd tjp-aquifer-assets
```

Integrity check after cloning: `python -m pip install Pillow` then `python docs/verify-assets.py`.
