import asyncio
import logging
from typing import List, Optional
from httpx import AsyncClient, HTTPStatusError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AsyncDataEngine:
    """Advanced Asynchronous Engine for high-performance data extraction."""
    
    def __init__(self, base_urls: List[str]):
        self.urls = base_urls
        self.results = []

    async def fetch_endpoint(self, client: AsyncClient, url: str) -> Optional[dict]:
        try:
            response = await client.get(url, timeout=10.0)
            response.raise_for_status()
            logger.info(f"Successfully fetched: {url}")
            return response.json()
        except HTTPStatusError as e:
            logger.error(f"Server error {e.response.status_code} at {url}")
        except Exception as e:
            logger.error(f"Connection error: {e}")
        return None

    async def run_pipeline(self):
        async with AsyncClient(headers={"User-Agent": "Enterprise-Data-Collector/1.0"}) as client:
            tasks = [self.fetch_endpoint(client, url) for url in self.urls]
            self.results = await asyncio.gather(*tasks)
            return [res for res in self.results if res]

if __name__ == "__main__":
    # Example using a public testing API
    endpoints = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/posts/2"
    ]
    engine = AsyncDataEngine(endpoints)
    final_data = asyncio.run(engine.run_pipeline())
    print(f"Processed {len(final_data)} high-priority records.")
