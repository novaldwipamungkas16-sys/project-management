import json,pathlib,datetime
from odoo import Command
from odoo.exceptions import AccessError
assert env.cr.dbname=='kopma_paper19_v1_test'
r=[]
def check(id,label,fn):
 try:
  with env.cr.savepoint():v=fn();assert v is not False
  r.append({'id':id,'feature':label,'status':'PASS','actual':v})
 except Exception as e:r.append({'id':id,'feature':label,'status':'FAIL','actual':str(e)})
k=env['res.users'].search([('login','=','audit_kasir1')]);g=env['res.users'].search([('login','=','audit_gudang')]);a=env['res.users'].search([('login','=','audit_admin')])
def denied(model,op):
 try: env[model].with_user(k).check_access(op)
 except AccessError:return True
 return False
def config_denied():
 try:
  with env.cr.savepoint():env['pos.config'].browse(1).with_user(k).write({'receipt_footer':'UNAUTHORIZED CHANGE'})
 except AccessError:return True
 return False
check('ACL_CONFIG','Kasir tidak boleh konfigurasi POS',config_denied)
check('ACL_USERS','Kasir tidak boleh membuat pengguna',lambda:denied('res.users','create'))
check('ACL_STOCK','Kasir tidak boleh mengubah stock.quant',lambda:denied('stock.quant','write'))
check('ROLE_GUDANG','Gudang boleh penyesuaian stok',lambda:env['stock.quant'].with_user(g).has_access('write'))
p=env['product.product'].search([('default_code','=','KPM-030')]);loc=env['pos.config'].browse(1).picking_type_id.default_location_src_id
before=p.qty_available
supplier=env.ref('stock.stock_location_suppliers');pt=env['stock.picking.type'].search([('code','=','incoming'),('warehouse_id','!=',False)],limit=1)
def receipt():
 picking=env['stock.picking'].with_user(g).create({'picking_type_id':pt.id,'location_id':supplier.id,'location_dest_id':loc.id,'origin':'AUDIT-BB18'})
 move=env['stock.move'].with_user(g).create({'product_id':p.id,'product_uom_qty':2,'product_uom':p.uom_id.id,'location_id':supplier.id,'location_dest_id':loc.id,'picking_id':picking.id})
 picking.action_confirm();move.quantity=2;move.picked=True;picking.button_validate();p.invalidate_recordset();assert picking.state=='done' and p.qty_available==before+2
 return {'picking':picking.id,'state':picking.state,'before':before,'after':p.qty_available}
check('BB18','Penerimaan barang ORM staf gudang',receipt)
def opname():
 q=env['stock.quant'].with_user(g).search([('product_id','=',p.id),('location_id','=',loc.id)],limit=1);old=q.quantity;q.with_context(inventory_mode=True).write({'inventory_quantity':old+1});q.with_context(inventory_mode=True).action_apply_inventory();assert q.quantity==old+1
 return {'quant':q.id,'before':old,'after':q.quantity,'scope':'opname digital simulasi; bukan stok fisik'}
check('BB19','Stock opname digital ORM staf gudang',opname)
def close():
 s=env['pos.session'].search([('config_id','=',2)],order='id desc',limit=1);s.cash_register_balance_end_real=s.cash_register_balance_end;s.with_user(a).action_pos_session_close();assert s.state=='closed' and s.move_id.state=='posted';return {'session':s.id,'state':s.state,'journal':s.move_id.id,'journal_state':s.move_id.state,'actor':'administrator; kasir belum diuji'}
check('BB25','Penutupan sesi ORM administrator',close)
orders=env['pos.order'].search([])
out={'timestamp':datetime.datetime.now().isoformat(),'database':env.cr.dbname,'tests':r,'orders':orders.read(['name','uuid','pos_reference','state','amount_total','payment_ids','picking_ids']),'moves':env['stock.move'].search([('picking_id','in',orders.picking_ids.ids)]).read(['product_id','quantity','state','picking_id','location_id','location_dest_id']),'products':env['product.product'].search([('default_code','=like','KPM-%')]).read(['name','default_code','qty_available','barcode','categ_id','pos_categ_ids','is_storable']),'groups':{u.login:u.all_group_ids.mapped('name') for u in k|g|a}}
env.cr.commit();pathlib.Path('/tmp/kopma_backend_results.json').write_text(json.dumps(out,indent=2,default=str));print(json.dumps(r,indent=2))
