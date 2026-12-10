from playwright.sync_api import sync_playwright
import json,pathlib,time,datetime,traceback
R=pathlib.Path('D:/KULIAH_UIN_MALANG/SMT 5/PROJECT MANAGEMENT/KOPMA_ODOO19_PROJECT');creds=json.loads((R/'backups/test_credentials.json').read_text());results=[]
def save(): (R/'testing/raw_data/browser_scenarios.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True)
 contexts=[]
 def login(who):
  c=b.new_context(viewport={'width':1366,'height':900});contexts.append(c);pg=c.new_page();pg.goto('http://localhost:10019/web/login?db=kopma_paper19_v1_test');pg.locator('[name=login]').fill(creds[who]['login']);pg.locator('[name=password]').fill(creds[who]['password']);pg.locator('button[type=submit]').click();pg.wait_for_url('**/odoo/**');pg.wait_for_timeout(2000);return c,pg
 c1,a=login('audit_kasir1');c2,z=login('audit_kasir2')
 def rpc(model,method,args=[],kw={}):
  d=c1.request.post('http://localhost:10019/web/dataset/call_kw/'+model+'/'+method,data={'jsonrpc':'2.0','method':'call','params':{'model':model,'method':method,'args':args,'kwargs':kw}}).json()
  if 'error' in d: raise RuntimeError(d['error'].get('data',{}).get('message',str(d['error'])))
  return d['result']
 def stock(code):return rpc('product.product','search_read',[[['default_code','=',code]]],{'fields':['qty_available']})[0]['qty_available']
 def orders():return rpc('pos.order','search_read',[[]],{'fields':['uuid','pos_reference','state','amount_total','lines','payment_ids','picking_ids']})
 def screen(pg,name):pg.screenshot(path=str(R/'documentation/screenshots'/name))
 def register(pg,n):
  pg.goto('http://localhost:10019/pos/ui/'+str(n));pg.wait_for_timeout(9000)
  if pg.get_by_role('button',name='Buka Sesi',exact=True).count():pg.get_by_role('button',name='Buka Sesi',exact=True).click();pg.wait_for_timeout(3000)
  if pg.get_by_role('button',name='Buka Kasir',exact=True).count():
   pg.get_by_role('button',name='Buka Kasir',exact=True).click();pg.wait_for_timeout(2500);print('OPEN_DIALOG',pg.locator('body').inner_text()[:1700]);print('OPEN_BUTTONS',pg.locator('button').all_text_contents())
  if pg.get_by_role('button',name='Buka Kasir',exact=True).count():pg.get_by_role('button',name='Buka Kasir',exact=True).click();pg.wait_for_timeout(2000)
  print('REGISTER',n,pg.locator('body').inner_text()[:1200])
 register(a,1);register(z,2);screen(a,'09_kasir1.png');screen(z,'10_kasir2.png')
 def sale(pg,product,label):
  pg.locator('.product').filter(has_text=product).first.click();pg.get_by_role('button',name='Pembayaran',exact=True).click();pg.wait_for_timeout(300);screen(pg,label+'_payment.png');pg.get_by_role('button',name='Validasi',exact=True).click();pg.wait_for_timeout(4500)
  text=pg.locator('body').inner_text();screen(pg,label+'_receipt.png');print('SALE',label,text[:420]);
  new=pg.get_by_role('button',name='Buat Pesanan Baru',exact=True)
  if not new.count():new=pg.get_by_role('button',name='New Order',exact=True)
  if not new.count():raise RuntimeError('Receipt/new-order absent: '+text[:600])
  if pg.get_by_role('button',name='Melanjutkan dengan fungsionalitas terbatas',exact=True).count():pg.get_by_role('button',name='Melanjutkan dengan fungsionalitas terbatas',exact=True).click()
  new.click();return text
 try:
  base=orders();before=stock('KPM-010');text=sale(a,'Produk Uji Sinkronisasi','A_online');a.wait_for_timeout(2000);after=stock('KPM-010');results.append({'scenario':'A','initial':before,'final':after,'orders_before':base,'orders_after':orders(),'receipt':text,'status':'PASS' if after==before-1 else 'FAIL'});save()
  for label,count in [('B',1),('C',5)]:
   before=stock('KPM-010');old=orders();c1.set_offline(True)
   probe=a.evaluate("async()=>{try{await fetch('/web/session/get_session_info',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({jsonrpc:'2.0',params:{}})});return 'reachable'}catch(e){return 'blocked'}}");blocked=probe=='blocked'
   assert blocked,'Backend reachable despite offline context'
   receipts=[]
   for j in range(count):receipts.append(sale(a,'Produk Uji Sinkronisasi',label+'_offline_'+str(j+1)))
   screen(a,label+'_offline_indicator.png');start=time.perf_counter();c1.set_offline(False)
   while time.perf_counter()-start<90:
    a.wait_for_timeout(700);now=orders()
    if len(now)>=len(old)+count:break
   elapsed=time.perf_counter()-start;after=stock('KPM-010');results.append({'scenario':label,'network_blocked':blocked,'created_offline':count,'initial':before,'final':after,'duration_seconds':elapsed,'orders_before':old,'orders_after':now,'receipts':receipts,'status':'PASS' if len(now)==len(old)+count and after==before-count else 'FAIL'});save();screen(a,label+'_reconnected.png')
  before=stock('KPM-009');old=orders();c1.set_offline(True);receipts=[]
  for j in range(5):receipts.append(sale(a,'Produk Uji Stok Terbatas','D_offline_'+str(j+1)))
  receipts.append(sale(z,'Produk Uji Stok Terbatas','D_online_kasir2'));z.wait_for_timeout(1500);start=time.perf_counter();c1.set_offline(False)
  while time.perf_counter()-start<90:
   a.wait_for_timeout(700);now=orders()
   if len(now)>=len(old)+6:break
  after=stock('KPM-009');results.append({'scenario':'D','initial':before,'offline_created':5,'online_created':1,'final':after,'duration_seconds':time.perf_counter()-start,'orders_before':old,'orders_after':now,'receipts':receipts,'status':'OBSERVED','negative':after<0});save();screen(a,'24_after_conflict.png')
  old=orders();before=stock('KPM-010');c1.set_offline(True);text=sale(a,'Produk Uji Sinkronisasi','E_retry');c1.set_offline(False);a.wait_for_timeout(5000);one=orders();c1.set_offline(True);a.wait_for_timeout(700);c1.set_offline(False);a.wait_for_timeout(5000);two=orders();results.append({'scenario':'E','initial':before,'final':stock('KPM-010'),'orders_before':old,'after_first_reconnect':one,'after_second_reconnect':two,'status':'PASS' if len(two)==len(one)==len(old)+1 else 'FAIL'});save()
 except Exception as e:
  results.append({'scenario':'BLOCKER','error':str(e),'traceback':traceback.format_exc()});save();print(traceback.format_exc());screen(a,'blocker.png')
 finally:
  for i,c in enumerate(contexts):c.storage_state(path=str(R/'backups'/('context'+str(i)+'.json')))
  b.close()
 print('SUMMARY',[(x['scenario'],x.get('status',x.get('error'))) for x in results])
