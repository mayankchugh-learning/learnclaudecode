"""
Fetch data from GitHub repositories using async httpx.

This script fetches CSV files from specified URLs, saves them to a timestamped
directory, and logs all operations including successes and failures.
"""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
from typing import List

import httpx


async def fetch_data_from_urls(urls: List[str]) -> dict:
    """
    Fetch data from multiple URLs asynchronously using httpx.

    Args:
        urls: List of URLs to fetch data from.

    Returns:
        Dictionary with URL as key and (filename, content) or error as value.
    """
    results = {}

    async with httpx.AsyncClient(timeout=30.0) as client:
        tasks = [fetch_single_url(client, url) for url in urls]
        responses = await asyncio.gather(*tasks, return_exceptions=True)

        for url, response in zip(urls, responses):
            results[url] = response

    return results


async def fetch_single_url(client: httpx.AsyncClient, url: str) -> tuple:
    """
    Fetch a single URL and return filename with content or error.

    Args:
        client: httpx AsyncClient instance.
        url: URL to fetch.

    Returns:
        Tuple of (filename, content) on success or (filename, error_message) on failure.
    """
    try:
        response = await client.get(url)
        response.raise_for_status()

        filename = Path(url).name
        return (filename, response.text)
    except httpx.HTTPError as e:
        filename = Path(url).name
        return (filename, f"HTTP Error: {str(e)}")
    except Exception as e:
        filename = Path(url).name
        return (filename, f"Error: {str(e)}")


def setup_logging(log_dir: Path) -> logging.Logger:
    """
    Setup logging configuration.

    Args:
        log_dir: Directory to store log files.

    Returns:
        Configured logger instance.
    """
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "fetchAPI.log"

    logger = logging.getLogger("fetchAPI")
    logger.setLevel(logging.INFO)

    handler = logging.FileHandler(log_file)
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger


def main():
    """Main function to orchestrate the data fetching process."""
    # URLs to fetch
    urls = [
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/dim_customer.csv",
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/dim_store.csv",
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/dim_date.csv",
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/dim_product.csv",
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/fact_sales.csv",
        "https://raw.githubusercontent.com/anshlambagit/AnshLambaYoutube/refs/heads/main/DBT_Masterclass/fact_returns.csv",
    ]

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Setup directories
    data_dir = Path(".claude/skills/fetchAPI/data") / timestamp
    log_dir = Path(".claude/skills/fetchAPI/logs") / timestamp

    # Setup logging
    logger = setup_logging(log_dir)

    logger.info("=" * 60)
    logger.info("Starting API data fetch process")
    logger.info(f"Timestamp: {timestamp}")
    logger.info(f"Number of URLs to fetch: {len(urls)}")
    logger.info("=" * 60)

    # Create data directory
    data_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"Data directory created: {data_dir}")

    # Fetch data
    logger.info("Starting async fetch operations...")
    results = asyncio.run(fetch_data_from_urls(urls))

    # Process results
    success_count = 0
    failure_count = 0

    for url, result in results.items():
        filename, content = result

        if isinstance(content, str) and not content.startswith("Error") and not content.startswith("HTTP"):
            # Success
            file_path = data_dir / filename
            file_path.write_text(content)
            logger.info(f"[SUCCESS] {filename} from {url}")
            logger.info(f"  Saved to: {file_path}")
            success_count += 1
        else:
            # Failure
            error_msg = content if isinstance(content, str) else str(content)
            logger.error(f"[FAILED] {filename} from {url}")
            logger.error(f"  Error: {error_msg}")
            failure_count += 1

    # Summary
    logger.info("=" * 60)
    logger.info("SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Total URLs processed: {len(urls)}")
    logger.info(f"Successful: {success_count}")
    logger.info(f"Failed: {failure_count}")
    logger.info(f"Data directory: {data_dir}")
    logger.info(f"Log directory: {log_dir}")
    logger.info("=" * 60)

    print(f"\nFetch process completed!")
    print(f"  Successful: {success_count}/{len(urls)}")
    print(f"  Failed: {failure_count}/{len(urls)}")
    print(f"  Data saved to: {data_dir}")
    print(f"  Logs saved to: {log_dir / 'fetchAPI.log'}")


if __name__ == "__main__":
    main()
