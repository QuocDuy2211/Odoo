from odoo import models, fields

class KnowledgeArticle(models.Model):
    _name = 'knowledge.article' 
    _description = 'Bai viet tri thuc'

    name = fields.Char(string='Tiêu đề bài viết', required=True) 
    content = fields.Html(string='Nội dung chi tiết')