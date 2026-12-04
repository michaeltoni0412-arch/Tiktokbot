import asyncio
from playwright.async_api import async_playwright
import random

async def run_bot():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        target_username = "rdcfhh5"  # CHANGE THIS
        
        print("🚀 Starting TikTok Bot...")
        
        for i in range(3):
            print(f"\n--- Creating Account {i+1} ---")
            context = await browser.new_context()
            page = await context.new_page()
            
            try:
                await page.goto("https://www.tiktok.com/signup")
                await page.wait_for_selector('input[name="email"]', timeout=10000)
                
                rand_num = random.randint(100000, 999999)
                email = f"user{rand_num}@example.com"
                password = f"Pass{rand_num}!"
                
                await page.fill('input[name="email"]', email)
                await page.fill('input[name="password"]', password)
                await page.click('button[type="submit"], div[data-testid="signup-button"]')
                
                print(f"✅ Created: {email}")
                
                # Follow target user
                await page.goto(f"https://www.tiktok.com/@{target_username}")
                await page.wait_for_timeout(3000)
                
                follow_btn = await page.query_selector('button[data-testid="follow-button"], span:text("Follow")')
                if follow_btn:
                    await follow_btn.click()
                    print(f"✅ Followed @{target_username}")
                else:
                    print("⚠️ Could not find Follow button.")
                    
            except Exception as e:
                print(f"❌ Error: {e}")
            finally:
                await context.close()
                await asyncio.sleep(5)
        
        await browser.close()
        print("\n🏁 Bot Finished!")

asyncio.run(run_bot())
