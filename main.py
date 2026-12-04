import asyncio
from playwright.async_api import async_playwright
import os
import sys

async def run_bot():
    target_username = os.getenv("rdcfhh5", "your_tiktok_username")
    
    print(f"🚀 Starting TikTok Bot... Target: @{target_username}")
    
    async with async_playwright() as p:
        # Launch Chromium in headless mode
        browser = await p.chromium.launch(headless=True)
        
        try:
            for i in range(3):
                print(f"\n--- Creating Account {i+1}/3 ---")
                context = await browser.new_context()
                page = await context.new_page()
                
                try:
                    # Go to signup
                    await page.goto("https://www.tiktok.com/signup")
                    
                    # Wait for email input
                    await page.wait_for_selector('input[name="email"]', timeout=10000)
                    
                    # Generate random credentials
                    rand_num = random.randint(100000, 999999)
                    email = f"user{rand_num}@example.com"
                    password = f"Pass{rand_num}!"
                    
                    # Fill form
                    await page.fill('input[name="email"]', email)
                    await page.fill('input[name="password"]', password)
                    
                    # Click signup button
                    await page.click('button[type="submit"], div[data-testid="signup-button"]')
                    
                    print(f"✅ Created: {email}")
                    
                    # Follow the target user
                    await page.goto(f"https://www.tiktok.com/@{target_username}")
                    await page.wait_for_timeout(5000)
                    
                    # Try multiple selectors for the Follow button
                    follow_btn = await page.query_selector('button[data-testid="follow-button"]')
                    if not follow_btn:
                        follow_btn = await page.query_selector('span:text("Follow")')
                    if not follow_btn:
                        follow_btn = await page.query_selector('div[role="button"]:has-text("Follow")')
                    
                    if follow_btn:
                        await follow_btn.click()
                        print(f"✅ Successfully followed @{target_username}")
                    else:
                        print("⚠️ Could not find Follow button.")
                        
                except Exception as e:
                    print(f"❌ Error with account {i+1}: {e}")
                    # Save screenshot for debugging
                    await page.screenshot(path=f"error_{i}.png")
                finally:
                    await context.close()
                    await asyncio.sleep(5)
            
            print("\n🏁 Bot Finished!")
            
        except Exception as e:
            print(f"💥 Critical Error: {e}")
            await browser.close()
            sys.exit(1)
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_bot())

