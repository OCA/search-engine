# Copyright 2026 Akretion (http://www.akretion.com).
# @author Florian Mounier <florian.mounier@akretion.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class SeBinding(models.Model):
    _inherit = "se.binding"

    def _contextualize(self, record):
        res = super()._contextualize(record)

        backend = self.backend_id
        return res.with_context(referential=f"{backend._name},{backend.id}")
