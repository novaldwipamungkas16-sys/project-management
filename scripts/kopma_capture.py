from playwright.sync_api import sync_playwright
import json,pathlib
R=pathlib.Path('D:/KULIAH_UIN_MALANG/SMT 5/PROJECT MANAGEMENT/KOPMA_ODOO19_PROJECT');cr=json.loads((R/'backups/test_credentials.json').read_text());out=[]
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True);c=b.new_context(viewport={'width':1366,'height':900});pg=c.new_page();pg.goto('http://localhost:10019/web/login?db=kopma_paper19_v1_test');pg.locator('[name=login]').fill(cr['audit_admin']['login']);pg.locator('[name=password]').fill(cr['audit_admin']['password']);pg.locator('button[type=submit]').click();pg.wait_for_timeout(3500)
 for id,name in [(70,'03_users.png'),(426,'05_products.png'),(425,'07_categories.png'),(417,'14_orders.png'),(378,'26_stock_report.png'),(345,'17_stock_moves.png'),(440,'25_sales_report.png')]:
  pg.goto('http://localhost:10019/odoo/action-'+str(id));pg.wait_for_timeout(3500);pg.screenshot(path=str(R/'documentation/screenshots'/name));text=pg.locator('body').inner_text();out.append({'action':id,'file':name,'url':pg.url,'text':text[:6500]});print(name,pg.url,text[:220])
  if id==70:
   pg.get_by_text('Kasir Demo Audit 1',exact=True).click();pg.wait_for_timeout(1500);pg.screenshot(path=str(R/'documentation/screenshots/04_user_rights.png'))
  if id==426:
   pg.get_by_text('Air Mineral 600 ml',exact=True).first.click();pg.wait_for_timeout(1500);pg.screenshot(path=str(R/'documentation/screenshots/06_product_detail.png'))
 b.close()
(R/'testing/raw_data/screenshot_pages.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
