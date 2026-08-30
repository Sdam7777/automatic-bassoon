#!/usr/bin/env python3
"""
Otakudesu Anime Downloader & GitHub Release Uploader
Automated script to scrape Bakemonogatari episode download links from Otakudesu,
download video files, and upload them as GitHub Release assets.
"""

import os
import re
import sys
import json
import time
import requests
from bs4 import BeautifulSoup

try:
    import cloudscraper
    HAS_CLOUDSCRAPER = True
except ImportError:
    HAS_CLOUDSCRAPER = False

try:
    from github import Github
    HAS_PYGITHUB = True
except ImportError:
    HAS_PYGITHUB = False


DEFAULT_ANIME_SLUG = "bakemonogatari-sub-indo"
BASE_URL = "https://otakudesu.cloud"
EPISODE_BASE_URL = "https://otakudesu.cloud/episode/bkgtr-episode-{}-sub-indo/"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
REPO_NAME = os.getenv("GITHUB_REPOSITORY", "")


def create_session():
    """Create a requests/cloudscraper session with browser-like headers."""
    if HAS_CLOUDSCRAPER:
        scraper = cloudscraper.create_scraper(
            browser={
                'browser': 'chrome',
                'platform': 'windows',
                'desktop': True
            }
        )
        return scraper
    else:
        session = requests.Session()
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7',
        })
        return session


def get_episode_page_links(session, anime_slug=DEFAULT_ANIME_SLUG):
    """Fetch all episode page URLs from the anime main page."""
    url = f"{BASE_URL}/anime/{anime_slug}/"
    print(f"[*] Fetching anime page: {url}")
    try:
        res = session.get(url, timeout=15)
        if res.status_code == 200:
            soup = BeautifulSoup(res.text, 'html.parser')
            episode_list = []
            for a in soup.find_all('a', href=True):
                href = a['href']
                if '/episode/' in href and href not in episode_list:
                    episode_list.append(href)
            if episode_list:
                episode_list.reverse()
                print(f"[+] Found {len(episode_list)} episode links from anime page.")
                return episode_list
    except Exception as e:
        print(f"[-] Could not fetch main anime page: {e}")

    print("[*] Using fallback episode URL generator (Ep 1 to 15)...")
    return [EPISODE_BASE_URL.format(i) for i in range(1, 16)]


def parse_download_links(session, episode_url):
    """Parse download links for different resolutions (1080p, 720p, 480p, 360p) from an episode page."""
    print(f"[*] Parsing episode page: {episode_url}")
    links = {}
    try:
        res = session.get(episode_url, timeout=15)
        if res.status_code != 200:
            print(f"[-] HTTP {res.status_code} when accessing {episode_url}")
            return links

        soup = BeautifulSoup(res.text, 'html.parser')

        # Parse Otakudesu download section
        download_blocks = soup.find_all('div', class_='download')
        for block in download_blocks:
            for li in block.find_all('li'):
                text = li.text.strip()
                resolution = None
                if '1080p' in text:
                    resolution = '1080p'
                elif '720p' in text:
                    resolution = '720p'
                elif '480p' in text:
                    resolution = '480p'
                elif '360p' in text:
                    resolution = '360p'

                if resolution:
                    if resolution not in links:
                        links[resolution] = {}
                    for a in li.find_all('a', href=True):
                        provider = a.text.strip()
                        href = a['href']
                        links[resolution][provider] = href

    except Exception as e:
        print(f"[-] Error parsing links from {episode_url}: {e}")

    return links


def download_file(url, output_path):
    """Download a file with progress display."""
    print(f"[*] Starting download from: {url}")
    print(f"[*] Target file: {output_path}")
    try:
        with requests.get(url, stream=True, timeout=30) as r:
            r.raise_for_status()
            total_size = int(r.headers.get('content-length', 0))
            downloaded = 0
            with open(output_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size > 0:
                            percent = (downloaded / total_size) * 100
                            mb_downloaded = downloaded / (1024 * 1024)
                            mb_total = total_size / (1024 * 1024)
                            sys.stdout.write(f"\r    [{percent:5.1f}%] {mb_downloaded:.1f}/{mb_total:.1f} MB")
                            sys.stdout.flush()
            print("\n[+] Download completed successfully!")
            return True
    except Exception as e:
        print(f"\n[-] Download failed: {e}")
        if os.path.exists(output_path):
            os.remove(output_path)
        return False


def upload_to_github_release(github_token, repo_name, tag_name, release_name, file_paths):
    """Upload downloaded files to a GitHub Release."""
    if not HAS_PYGITHUB:
        print("[-] PyGithub is not installed. Run `pip install pygithub` to enable GitHub Release uploads.")
        return False

    if not repo_name:
        print("[-] GITHUB_REPOSITORY environment variable not set.")
        return False

    print(f"[*] Connecting to GitHub repository: {repo_name}...")
    try:
        g = Github(github_token)
        repo = g.get_repo(repo_name)

        try:
            release = repo.get_release(tag_name)
            print(f"[+] Found existing Release: {release.title}")
        except Exception:
            print(f"[*] Creating new Release: {tag_name} - {release_name}")
            release = repo.create_git_release(
                tag=tag_name,
                name=release_name,
                message=f"Release containing Bakemonogatari anime episodes.",
                draft=False,
                prerelease=False
            )

        uploaded_assets = []
        for file_path in file_paths:
            if not os.path.isfile(file_path):
                print(f"[-] File not found: {file_path}")
                continue

            file_name = os.path.basename(file_path)
            print(f"[*] Uploading {file_name} ({os.path.getsize(file_path) / (1024*1024):.1f} MB) to GitHub Release...")

            existing_assets = release.get_assets()
            for asset in existing_assets:
                if asset.name == file_name:
                    print(f"[*] Asset {file_name} already uploaded. Deleting previous version...")
                    asset.delete_asset()
                    break

            asset = release.upload_asset(file_path, label=file_name)
            print(f"[+] Successfully uploaded asset: {asset.browser_download_url}")
            uploaded_assets.append(asset.browser_download_url)

        return uploaded_assets

    except Exception as e:
        print(f"[-] GitHub Release error: {e}")
        return False


def main():
    print("==================================================")
    print(" Otakudesu Anime Downloader & GitHub Release Uploader ")
    print(" Anime Target: Bakemonogatari (15 Episodes) ")
    print("==================================================")

    session = create_session()
    episodes = get_episode_page_links(session)

    scraped_data = []
    downloaded_files = []

    for idx, ep_url in enumerate(episodes, start=1):
        print(f"\n--- Episode {idx}/{len(episodes)} ---")
        links = parse_download_links(session, ep_url)
        ep_info = {
            "episode": idx,
            "url": ep_url,
            "downloads": links
        }
        scraped_data.append(ep_info)

        for res, providers in links.items():
            print(f"  [{res}] Providers: {', '.join(providers.keys())}")
            if res in ['1080p', '720p']:
                for prov, dl_url in providers.items():
                    filename = f"Bakemonogatari_Ep_{idx:02d}_{res}.mp4"
                    if download_file(dl_url, filename):
                        downloaded_files.append(filename)
                        break
                if downloaded_files and downloaded_files[-1].startswith(f"Bakemonogatari_Ep_{idx:02d}"):
                    break

    with open("episodes.json", "w", encoding="utf-8") as f:
        json.dump(scraped_data, f, indent=2, ensure_ascii=False)
    print(f"\n[+] Saved episode metadata to episodes.json")

    if downloaded_files and GITHUB_TOKEN and REPO_NAME:
        upload_to_github_release(
            github_token=GITHUB_TOKEN,
            repo_name=REPO_NAME,
            tag_name="v1.0-bakemonogatari",
            release_name="Bakemonogatari Sub Indo (Full Episodes)",
            file_paths=downloaded_files
        )


if __name__ == "__main__":
    main()
