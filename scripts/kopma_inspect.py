import json, pathlib, inspect
out={'database':env.cr.dbname,'company':env.company.read(['name','currency_id']), 'users':env['res.users'].search([('share','=',False)]).read(['name','login','lang','tz']), 'pos':env['pos.config'].search([]).read(['name','picking_type_id','payment_method_ids']), 'orders':env['pos.order'].search([]).read(['name','pos_reference','amount_total','state','picking_ids','session_id']), 'products':env['product.product'].search([('default_code','=like','KPM-%')]).read(['default_code','name','barcode','list_price','standard_price','qty_available','is_storable']), 'modules':env['ir.module.module'].search([('state','=','installed')]).mapped('name')}
out['models']={}
for m in ['res.users','res.partner','product.template','product.product','pos.config','pos.session','pos.order','pos.order.line','pos.payment','stock.quant','stock.move','stock.move.line','stock.picking','stock.location']:
 out['models'][m]={n:{'type':f.type,'relation':getattr(f,'comodel_name',None)} for n,f in env[m]._fields.items() if f.type in ['many2one','one2many','many2many']}
for model in ['pos.config','pos.session','res.users']:
 out[model+'_fields']={k:str(f.type) for k,f in env[model]._fields.items()}
pathlib.Path('/tmp/kopma_inspect_'+env.cr.dbname+'.json').write_text(json.dumps(out,indent=2,default=str))
print('INSPECT_OK',env.cr.dbname,len(out['products']),len(out['orders']))
