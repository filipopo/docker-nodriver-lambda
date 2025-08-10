import nodriver as uc

async def handler():
    browser = await uc.start(headless=True)
    page = await browser.get('https://example.com')

if __name__ == '__main__':
    uc.loop().run_until_complete(handler())
