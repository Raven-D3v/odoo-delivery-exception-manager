
from odoo import models, fields, _
from odoo.exceptions import UserError


class DeliveryException(models.Model):
    _name = 'delivery.exception'
    _description = 'Delivery Exception'
    _order = 'create_date desc'

    name = fields.Char(
        string='Reference',
        required=True,
        default='New'
    )

    picking_id = fields.Many2one(
        'stock.picking',
        string='Delivery',
        required=True
    )

    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        related='picking_id.partner_id',
        store=True,
        readonly=True
    )

    issue_type = fields.Selection([
        ('delay', 'Delayed Delivery'),
        ('partial', 'Partial Delivery'),
        ('failed', 'Failed Delivery'),
        ('damaged', 'Damaged Product'),
        ('other', 'Other')
    ], string='Issue Type', required=True)

    reason = fields.Selection([
        ('stock', 'Insufficient Stock'),
        ('transport', 'Transportation Problem'),
        ('customer', 'Customer Unavailable'),
        ('warehouse', 'Warehouse Issue'),
        ('other', 'Other')
    ], string='Reason', required=True)

    priority = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent')
    ], string='Priority', default='medium', required=True)

    description = fields.Text(
        string='Problem Description',
        required=True
    )

    assigned_to = fields.Many2one(
        'res.users',
        string='Assigned To',
        default=lambda self: self.env.user
    )

    state = fields.Selection([
        ('new', 'New'),
        ('review', 'Under Review'),
        ('resolved', 'Resolved')
    ], string='Status', default='new', required=True)

    resolution_note = fields.Text(
        string='Resolution Note'
    )

    def action_start_review(self):
        for record in self:
            record.state = 'review'

    def action_resolve(self):
        for record in self:
            if not record.resolution_note:
                raise UserError(
                    _('Please enter a resolution note first.')
                )
            record.state = 'resolved'

    def action_reset(self):
        for record in self:
            record.state = 'new'
