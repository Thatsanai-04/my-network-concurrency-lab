import asyncio
import aiohttp

async def fetch_url(session, url):
    print(f"Starting download: {url}")
    async with session.get(url) as response:
        data = await response.text()
        print(f"Finished download: {url}, Status Code: {response.status}")

async def main():
    urls = [
        "https://www.yahoo.com/",
        "https://www.rbru.ac.th",
        "https://www.ox.ac.uk/",
    ]
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        await asyncio.gather(*tasks)

asyncio.run(main())