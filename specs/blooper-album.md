# Original Blooper Album

The [original F18 activity][feature] keeps up to 30 humorous thumbnails. At capacity the next entry does not displace anything unless the player confirms replacement of a named entry that still exists. Replacement stays in that slot; it does not reorder the album. A duplicate entry ID returns the existing entry before the capacity or replacement rules, even after reload. A successful explicit removal frees a slot for a later append. These rules apply to the album, not mission custody or review.

The [original album coordinator][album] marks stored thumbnails as privacy-masked and uses a masked derivative instead of changing the source observation. Its [local thumbnail export routine][export] applies masking and reports compliance from detected regions. The [original feature specification][feature] does not offer online sharing in 1.0. Do not use the album to bypass the separate survey review/export gates.

The [prepared cases](../fixtures/blooper-album/0.1.0/cases.json) cover membership, order, the confirmation gate, and duplicate rejection after restore. The privacy flag describes a prepared, already-masked thumbnail; these cases use no images and do not verify detection, masking quality, real storage, or an export implementation. They add no pickup, camera or cosmetic behavior, storage location, reward, or online publication.

[feature]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
[album]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/BlooperAlbumAndCosmetics.cs#L151-L238
[export]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/BlooperAlbumAndCosmetics.cs#L241-L269
