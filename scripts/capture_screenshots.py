"""Genuine browser checks and screenshots on a network-enabled CI runner."""
import base64,json,os,subprocess,time,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
os.environ['ACCELERATOR_DB']='runtime/screenshots.sqlite'
server=subprocess.Popen(['python','-m','streamlit','run','app.py','--server.address','127.0.0.1','--server.port','8501','--server.headless','true','--browser.gatherUsageStats','false'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            with urllib.request.urlopen('http://127.0.0.1:8501/_stcore/health',timeout=1) as response:
                if response.status==200:break
        except Exception:time.sleep(.5)
    else:raise RuntimeError('Streamlit did not become healthy')
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='chrome',headless=True)
        page=browser.new_page(viewport={'width':1440,'height':1100},device_scale_factor=1)
        page.goto('http://127.0.0.1:8501',wait_until='networkidle')
        page.get_by_role('heading',name='Executive Dashboard',exact=True).wait_for()
        page.get_by_text('Metadata complete',exact=True).wait_for()
        page.screenshot(path='screenshots/01-executive-dashboard.png',full_page=False)
        page.get_by_text('Data Catalog and Metadata',exact=True).first.click()
        page.get_by_role('heading',name='Data Catalog and Metadata',exact=True).wait_for()
        page.get_by_role('button',name='Generate metadata draft',exact=True).click()
        page.get_by_label('Draft business definition',exact=True).wait_for()
        page.screenshot(path='screenshots/02-data-catalog.png',full_page=False)
        page.get_by_text('Master Data Management',exact=True).first.click()
        page.get_by_role('heading',name='Master Data Management',exact=True).wait_for()
        page.get_by_text('Explainable duplicate candidates',exact=True).wait_for()
        page.get_by_text('matching_evidence',exact=False).wait_for(state='visible')
        page.screenshot(path='screenshots/03-master-data-management.png',full_page=False)
        page.get_by_text('Value Realization',exact=True).first.click()
        page.get_by_role('heading',name='Value Realization',exact=True).wait_for()
        page.screenshot(path='screenshots/04-value-realization.png',full_page=False)
        assert not page.locator('[data-testid="stException"]').count()
        browser.close()
    # Small base64 chunks allow the connected GitHub API to return genuine image bytes.
    # Only synthetic application screenshots are emitted; no credentials or user data.
    for path in sorted(Path('screenshots').glob('*.png')):
        encoded=base64.b64encode(path.read_bytes()).decode()
        print('SCREENSHOT_BEGIN '+path.name,flush=True)
        for i in range(0,len(encoded),2000):print('SCREENSHOT_CHUNK '+encoded[i:i+2000],flush=True)
        print('SCREENSHOT_END '+path.name,flush=True)
    print('BROWSER_CHECKS_PASSED: four actual application pages rendered and captured',flush=True)
finally:
    server.terminate()
    try:server.wait(timeout=10)
    except subprocess.TimeoutExpired:server.kill()
