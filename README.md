# Bakemonogatari Subtitle Indonesia - Otakudesu Downloader

Automated scraper and downloader script to collect Bakemonogatari (15 Episodes) from Otakudesu and upload them to GitHub Releases.

## Features
- Scrapes Otakudesu episode links for **Bakemonogatari** (Episode 1 to 15).
- Parses download resolutions (1080p, 720p, 480p, 360p) and providers.
- Prioritizes high quality downloads (1080p / 720p).
- Automated uploading to GitHub Releases via PyGithub.

## Files
- `otakudesu_downloader.py`: Main Python script for scraping, downloading, and uploading.
- `episodes.json`: Generated JSON metadata containing all episode download links and providers.
- `LINKS.md`: Summary table of episode links and resolutions.

## Direct Link Directory

| Episode | Otakudesu Page Link | Quality Priority | Status |
|---|---|---|---|
| Episode 01 | [otakudesu.cloud/episode/bkgtr-episode-1-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-1-sub-indo/) | 1080p / 720p | Indexed |
| Episode 02 | [otakudesu.cloud/episode/bkgtr-episode-2-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-2-sub-indo/) | 1080p / 720p | Indexed |
| Episode 03 | [otakudesu.cloud/episode/bkgtr-episode-3-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-3-sub-indo/) | 1080p / 720p | Indexed |
| Episode 04 | [otakudesu.cloud/episode/bkgtr-episode-4-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-4-sub-indo/) | 1080p / 720p | Indexed |
| Episode 05 | [otakudesu.cloud/episode/bkgtr-episode-5-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-5-sub-indo/) | 1080p / 720p | Indexed |
| Episode 06 | [otakudesu.cloud/episode/bkgtr-episode-6-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-6-sub-indo/) | 1080p / 720p | Indexed |
| Episode 07 | [otakudesu.cloud/episode/bkgtr-episode-7-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-7-sub-indo/) | 1080p / 720p | Indexed |
| Episode 08 | [otakudesu.cloud/episode/bkgtr-episode-8-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-8-sub-indo/) | 1080p / 720p | Indexed |
| Episode 09 | [otakudesu.cloud/episode/bkgtr-episode-9-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-9-sub-indo/) | 1080p / 720p | Indexed |
| Episode 10 | [otakudesu.cloud/episode/bkgtr-episode-10-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-10-sub-indo/) | 1080p / 720p | Indexed |
| Episode 11 | [otakudesu.cloud/episode/bkgtr-episode-11-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-11-sub-indo/) | 1080p / 720p | Indexed |
| Episode 12 | [otakudesu.cloud/episode/bkgtr-episode-12-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-12-sub-indo/) | 1080p / 720p | Indexed |
| Episode 13 | [otakudesu.cloud/episode/bkgtr-episode-13-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-13-sub-indo/) | 1080p / 720p | Indexed |
| Episode 14 | [otakudesu.cloud/episode/bkgtr-episode-14-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-14-sub-indo/) | 1080p / 720p | Indexed |
| Episode 15 | [otakudesu.cloud/episode/bkgtr-episode-15-sub-indo/](https://otakudesu.cloud/episode/bkgtr-episode-15-sub-indo/) | 1080p / 720p | Indexed |

## Usage
Run the downloader script locally or in a CI/CD environment:
```bash
python otakudesu_downloader.py
```
