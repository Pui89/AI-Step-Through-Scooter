# Real-image source register — AI Step-Through Scooter

Checked 2026-12-02. Candidate only; no image downloaded or accepted.

## Image Dataset for Roadway Flooding
- Source: https://data.mendeley.com/datasets/t395bwcvbw/1
- DOI: https://doi.org/10.17632/t395bwcvbw.1
- 441 annotated roadway flood images; page states CC BY 4.0.
- Decision: PENDING. Candidate wet-road/flood perception, not scooter-specific or rider-POV evidence.

## COCO 2017 street-scene photos — individual license required
- Dataset: https://cocodataset.org/#home
- Curated source register: https://pictograph.io/datasets/pictograph-research/street-scenes
- The curated derivative reports that source photos retain individual Flickr licenses (295 CC BY 2.0 and 5 public-domain/no-known-restrictions in that derivative).
- Decision: PENDING. Use only exact individual photo IDs after original COCO/Flickr license and attribution are checked. “Motorcycle” label does not establish step-through scooter geometry.

## Additional candidate triage — StreetSurfaceVis
- Source record: https://zenodo.org/records/11449976
- Creators: Alexandra Kapp, Edith Hoffmann, Esther Weigmann, Helena Mihaljevic; 9,122 street-level images from Germany with road-surface type/quality labels.
- Indexed record reports CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/ . Exact underlying image rights, ShareAlike implications, privacy and per-image capture metadata remain to be reviewed.
- Relevance: environment-only wet/rough/road-surface candidate if selected frames show those conditions; it is not scooter geometry or rider-POV evidence.
- Decision: PENDING / HOLD. No exact original image accepted or downloaded.

## Rejected candidate — Road Surface Image Dataset with Detailed Annotations
- Source: https://data.mendeley.com/datasets/w86hvkrzc5/1
- Despite the CC BY 4.0 page label, the dataset states its images were captured in China. Reject under PUI89's no-China-origin dataset rule; do not download.

Gate: 0 accepted / 0 downloaded / 0 hashed / 0 perception runs.

## New exact-asset lead — Old Honda scooter photograph (2026-12-02)
- Asset ID: SCOOT-COMMONS-OLD-HONDA-SCOOTER-20241027
- Source page: https://commons.wikimedia.org/wiki/File:Old_Honda_scooter.jpg
- Creator: Syced; source page states own work. Capture coordinates are recorded at 35.674797, 139.691636 (Tokyo, Japan); creator country: UNKNOWN; publisher/source: Wikimedia Commons.
- Licence: CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/ ; source page permits commercial use. Original JPEG reported 4080×3072, 6.99 MB.
- Intended use: geometry/appearance reference for an old scooter only; not step-through classification ground truth, rider POV, wet-road/flood imagery or model benchmark evidence. Verify that its frame geometry matches PUI89's intended step-through class before use.
- Decision: DISCOVERED / SOURCE VERIFIED / LICENCE VERIFIED / RIGHTS REVIEW REQUIRED / NOT DOWNLOADED. No local SHA-256 or inference.
