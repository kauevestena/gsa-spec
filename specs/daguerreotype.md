# Daguerreotype Sepia Filter · Filtro Sépia Daguerreótipo

The original São Datum tablet’s Settings tab toggles the Daguerreotype filter
independently of retro dithering. Preserve its [English and Brazilian
Portuguese names][en] ([Portuguese][pt]). It starts off in the original
controller and needs no medal, contract, equipment purchase or campaign
completion. The separate [postgame city point view](hist-11-postgame-point-view.md)
has its own unlock. Do not grant that unlock when using Sepia.

## Display only

Enable the screen colormap when either display switch is on; disabling one
leaves the other unchanged. This is a visual treatment of an existing screen,
not a camera or lens setting. The original tablet calls a presentation
controller, which adjusts shader uniforms. A port must not apply the effect
to stored sensor images, scientific thumbnails, privacy masks, export data,
calibration, camera clocks, quality reports or reward calculations. Preserve
the original [F18 acceptance boundary][f18]. The fixture does not confer
campaign progress or claim player-client integration.

## Reference output

[Fixture 0.1.0](../fixtures/daguerreotype/0.1.0/cases.json) covers selected input
screen colors, UV positions, Bayer cells and both independent switches.
Numbers are normalized shader input/output channels; they do not prescribe
a display color space or a particular hardware texture format. The original
effect uses 32 quantization steps, 0.65 dither strength when enabled and
0.88 Sepia blend when enabled. It computes luminance from the dithered
color, blends toward warm monochrome, applies a vignette, and passes input
alpha through unchanged. See the [shader][shader] and [toggle plumbing][settings].
The fixture is not a renderer or a reference photograph.

When a port implements the filter, use matched camera/input replays to show
the display changes and returns to the baseline when both switches are off.
Use the same acquisitions with the switches off/on/off and compare stored
images and the survey/QC/settlement records separately; a screen comparison
alone does not establish those boundaries.

Run `python -m unittest discover -s tests -p test_daguerreotype.py`.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1274-L1275
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1274-L1275
[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md#L21-L53
[shader]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/shaders/retro_dither.gdshader#L3-L40
[settings]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L200-L214
