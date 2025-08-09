from odoo import models, fields

class Todo(models.Model):
  _name = 'todo.list'
  _description = 'Todo List'

  name = fields.Char(string='Task', required=True)
  is_complete = fields.Boolean(string='Done', default=False)