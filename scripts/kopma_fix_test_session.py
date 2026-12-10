assert env.cr.dbname=='kopma_paper19_v1_test'
for s in env['pos.session'].search([('state','=','closed'),('stop_at','=',False)]):
 print('REPAIR_TEST_SESSION',s.id,'stop_at from existing write_date',str(s.write_date));s.stop_at=s.write_date
env.cr.commit()
