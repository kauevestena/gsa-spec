# Original LiDAR preview diagnostic · Diagnóstico da prévia LiDAR

The ordinary-city Technical tablet separates **nominal primary rays per
second**, **scheduled preview primary rays per second** and the display
ring's **currently retained preview points / capacity**.

| Platform | Profile | Nominal primary rays/s | Scheduled preview primary rays/s |
| --- | --- | ---: | ---: |
| Kombi | L4 | 1,000 | 1,000 |
| Pickup | L5 | 8,000 | 4,000 |
| Van | L6 | 16,000 | 4,000 |

With the van, 32 channels × 100 azimuths × 5 scans/s gives 16,000
nominal primary rays/s. With channel step 4, the preview chooses
eight channels per azimuth: 8 × 100 × 5 = 4,000 scheduled primary rays/s.
In Portuguese: *raios primários programados não são retornos aceitos,
pontos desenhados, densidade ou quadros por segundo*.

The number of preview points retained in the display ring cannot exceed
**18,000**. That cap is not a product storage limit, and the renderer may
receive fewer samples than acquisition produces. Toggling the displayed
cloud does not toggle LiDAR acquisition or clear this ring; while hidden,
the original scene skips sending new samples to that drawing ring. A
displayed overview is not proof of accepted coverage or density. Profiles
shown here are ordinary previews, not the separate scientific contract
channel steps, capture ranges, or quality requirements. This reference
does not change any of those, and supplies no measured FPS.

The [prepared profile and switch witnesses][fixture] pin the original
numbers and same-input visibility switches. They use no live sensor,
stored observations, product masks or mission state.

[fixture]: ../fixtures/original-lidar-preview-diagnostic/0.1.0/profiles.json
[tablet]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/advanced-survey-tablet.md
[presenter]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/AdvancedSurveyPresenter.cs#L42-L56
[scene]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1658-L1691

Original sources: [tablet notes][tablet], [presenter calculation][presenter],
and [recording before drawing][scene].
