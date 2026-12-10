from odoo import models, _
from odoo.exceptions import AccessError


class PosConfig(models.Model):
    _inherit = 'pos.config'

    # Native POS user ACL permits write for operational fields. Block only
    # audited business configuration fields; leave native session counters intact.
    _kopma_manager_fields = frozenset({
        'name', 'payment_method_ids', 'journal_id', 'picking_type_id',
        'company_id', 'currency_id', 'active', 'module_pos_restaurant',
        'receipt_header', 'receipt_footer', 'cash_control',
        'iface_tax_included', 'pricelist_id', 'available_pricelist_ids',
    })

    def write(self, vals):
        if (self._kopma_manager_fields.intersection(vals)
                and not self.env.su
                and not self.env.user.has_group('point_of_sale.group_pos_manager')):
            raise AccessError(_('Only POS administrators may change protected POS settings.'))
        return super().write(vals)
