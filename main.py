import asyncio
from console.home import Home

async def main():
	home = Home()
	
	await home.getPage()
	
if __name__ == "__main__":
	asyncio.run(main())
