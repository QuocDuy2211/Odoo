{
    'name': 'Ứng dụng Tri thức của tôi',
    'version': '1.0',
    'summary': 'Quản lý tài liệu nội bộ',
    'depends': ['base'], # Báo cho Odoo biết module này cần những tính năng cơ bản
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
}