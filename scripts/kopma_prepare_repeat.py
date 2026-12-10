import pathlib,json,datetime
assert env.cr.dbname=='kopma_paper19_v1_test'
r=[]
loc=env['pos.config'].browse(1).picking_type_id.default_location_src_id
for code,target in [('KPM-009',3),('KPM-010',30)]:
 p=env['product.product'].search([('default_code','=',code)],limit=1);q=env['stock.quant'].search([('product_id','=',p.id),('location_id','=',loc.id)],limit=1);before=q.quantity;q.with_context(inventory_mode=True).inventory_quantity=target;q.with_context(inventory_mode=True).action_apply_inventory();r.append({'sku':code,'before':before,'after':q.quantity,'reason':'baseline NEW repeat run; preserves previous run -3 in raw data'})
pathlib.Path('/tmp/repeat_baseline.json').write_text(json.dumps(r,indent=2));env.cr.commit();print(r)
