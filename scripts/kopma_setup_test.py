import secrets,json,pathlib
from odoo import Command
assert env.cr.dbname=='kopma_paper19_v1_test'
# Neutralize cloned services; never execute production mail or cron jobs.
env['ir.cron'].search([]).write({'active':False})
env['ir.mail_server'].search([]).write({'active':False})
env['ir.config_parameter'].sudo().set_param('web.base.url','http://localhost:10019')
env['ir.config_parameter'].sudo().set_param('database.is_neutralized',True)
env['ir.config_parameter'].sudo().set_param('database.uuid',secrets.token_hex(16))
users={}
for login,name,groups in [('audit_admin','Administrator Demo Audit',['base.group_system','point_of_sale.group_pos_manager','stock.group_stock_manager']),('audit_kasir1','Kasir Demo Audit 1',['point_of_sale.group_pos_user']),('audit_kasir2','Kasir Demo Audit 2',['point_of_sale.group_pos_user']),('audit_gudang','Staf Gudang Demo Audit',['stock.group_stock_user'])]:
 u=env['res.users'].search([('login','=',login)],limit=1)
 pw=secrets.token_urlsafe(24)
 vals={'name':name,'login':login,'password':pw,'lang':'id_ID','tz':'Asia/Jakarta','group_ids':[Command.set([env.ref(g).id for g in ['base.group_user']+groups])]}
 if u:u.write(vals)
 else:u=env['res.users'].with_context(no_reset_password=True).create(vals)
 users[login]={'login':login,'password':pw,'id':u.id}
# Preserve original ten SKUs; extend only cloned database with twenty simulated products.
data=[('Keripik Singkong','Makanan ringan',7000,4500),('Wafer Cokelat','Makanan ringan',4000,2800),('Kacang Panggang','Makanan ringan',6000,4000),('Permen Mint','Makanan ringan',3000,1800),('Kopi Botol','Minuman',8000,5500),('Jus Jeruk Kotak','Minuman',6000,4000),('Minuman Isotonik','Minuman',7000,4800),('Bubur Instan','Makanan instan',5000,3500),('Mi Gelas','Makanan instan',2500,1700),('Sup Instan','Makanan instan',4500,3000),('Pensil HB','Alat tulis',2500,1500),('Penghapus','Alat tulis',2000,1100),('Penggaris 30 cm','Alat tulis',4000,2500),('Tisu Saku','Kebutuhan sehari-hari',3000,1800),('Masker Satuan','Kebutuhan sehari-hari',2000,1000),('Baterai AA Paket','Kebutuhan sehari-hari',10000,7000),('Sabun Mandi','Produk kebersihan',5000,3500),('Pasta Gigi Mini','Produk kebersihan',7000,4800),('Sampo Sachet Paket','Produk kebersihan',5000,3200),('Sabun Cuci Piring','Produk kebersihan',6000,4200)]
location=env['pos.config'].search([],limit=1).picking_type_id.default_location_src_id
for i,(name,cat,price,cost) in enumerate(data,11):
 sku='KPM-%03d'%i
 if env['product.product'].search_count([('default_code','=',sku)]):continue
 pc=env['product.category'].search([('name','=',cat)],limit=1) or env['product.category'].create({'name':cat})
 poscat=env['pos.category'].search([('name','=',cat)],limit=1) or env['pos.category'].create({'name':cat})
 p=env['product.product'].create({'name':name,'default_code':sku,'barcode':'KPMTEST%04d'%i,'list_price':price,'standard_price':cost,'type':'consu','is_storable':True,'available_in_pos':True,'categ_id':pc.id,'pos_categ_ids':[Command.set(poscat.ids)],'taxes_id':[Command.clear()],'description_sale':'DATA SIMULASI AKADEMIK'})
 q=env['stock.quant'].with_context(inventory_mode=True).create({'product_id':p.id,'location_id':location.id,'inventory_quantity':30})
 q.action_apply_inventory()
for u in env['res.users'].search([('share','=',False)]):u.tz='Asia/Jakarta'
configs=env['pos.config'].search([],order='id')
for i,c in enumerate(configs,1):
 if not c.current_session_id:c.name='KOPMA — Kasir %s'%i
 c.show_product_images=True
# JSON contains generated fixture credentials, copied only into restricted local directory.
pathlib.Path('/tmp/kopma_test_credentials.json').write_text(json.dumps(users))
env.cr.commit()
print('SETUP_OK products',env['product.product'].search_count([('default_code','=like','KPM-%')]),'demo_roles',len(users))
