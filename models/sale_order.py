from odoo import models,fields,api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    overall_discount = fields.Float(string="Overall Discount", default=0.0)

    approved_by = fields.Many2one('res.users', string="Approved By")
    approved_date = fields.Date(string="Approved Date")

    state = fields.Selection(selection_add=[('waiting_discount_approval','Waiting Discount Approval')])
    approval_state = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
    ], string="Approval Status", default='not_required', readonly=True, copy=False)

    def action_request_approval(self):
        for record in self:
            if record.approval_state in ('pending', 'approved'):
                continue

            if record.overall_discount >= 10.0:
                record.write({
                    'state': 'waiting_discount_approval',
                    'approval_state': 'pending'
                })
            else:
                raise UserError("This order does not require special approval.")
        return True


    def action_confirm(self):
        for order in self:
            if not self.env.user.has_group('sales_team.group_sale_manager'):
                raise UserError("You do not have the permissions to confirm this order.")
            if order.overall_discount > 10.0 and order.approval_state != 'approved':
                raise UserError("You cannot confirm orders with discount above 10% without approval.")
        return super().action_confirm()

    def approve_discount(self):
        self.ensure_one()

        if self.state == 'sale' or self.approval_state == 'approved':
            return True

        if not self.env.user.has_group('sales_team.group_sale_manager'):
            raise UserError("You do not have the permissions to approve discounts.")

        self.write({
            'approved_by': self.env.user.id,
            'approved_date': fields.Date.today(),
            'approval_state': 'approved',
            'state': 'draft' if self.state == 'waiting_discount_approval' else self.state})

        #return super(SaleOrder, self).action_confirm()
        return True