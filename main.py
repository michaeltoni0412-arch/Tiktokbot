import asyncio
from playwright.async_api import async_playwright
import random
import os

async def run_bot():
    # Get your username from environment variable or set it here
    target_username = os.getenv("rdcfhh5", "your_tiktok_username")
    
    async with async_playwright() as p:
        # Use headless=True for GitHub Actions (no screen needed)
        browser = await p.chromium.launch(headless=True)
        
        print(f"🚀 Starting TikTok Bot... Target: @{target_username}")
        
        # Create 3 new accounts
        for i in range(3):
            print(f"\n--- Creating Account {i+1}/3 ---")
            context = await browser.new_context()
            page = await context.new_page()
            
            try:
                # Go to signup
                await page.goto("https://www.tiktok.com/signup")
                await page.wait_for_selector('input[name="email"]', timeout=10000)
                
                # Generate random credentials
                rand_num = random.randint(100000, 999999)
                email = f"user{rand_num}@example.com"
                password = f"Pass{rand_num}!"
                
                # Fill form
                await page.fill('input[name="email"]', email)
                await page.fill('input[name="password"]', password)
                
                # Click signup button (adjust selector if TikTok changes UI)
                await page.click('button[type="submit"], div[data-testid="signup-button"]')
                
                print(f"✅ Created: {email}")
                
                # Follow the target user
                await page.goto(f"https://www.tiktok.com/@{target_username}")
                await page.wait_for_timeout(3000)
                
                # Look for Follow button
                follow_btn = await page.query_selector('button[data-testid="follow-button"], span:text("Follow")')
                if follow_btn:
                    await follow_btn.click()
                    print(f"✅ Successfully followed @{target_username}")
                else:
                    print("⚠️ Could not find Follow button.")
                    
            except Exception as e:
                print(f"❌ Error with account {i+1}: {e}")
            finally:
                await context.close()
                # Wait between actions to avoid detection
                await asyncio.sleep(random.uniform(5, 10))
        
        await browser.close()
        print("\n🏁 Bot Finished!")

if __name__ == "__main__":
    asyncio.run(run_bot())
