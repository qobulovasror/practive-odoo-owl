from odoo import api, fields, models

class OwlTodo(models.Model):
    _name = 'owl.todo.list'
    _description = 'OWL Todo List'

    name = fields.Char(string='Task', required=True)
    is_complete = fields.Boolean(string='Done', default=False)
    