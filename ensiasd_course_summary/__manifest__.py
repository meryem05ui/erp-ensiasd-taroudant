{
    'name': 'ENSIASD - Resume de cours par IA',
    'version': '20.0.5.1.0',
    'summary': 'Le professeur depose un support, genere un resume par IA locale (Ollama), le valide puis le publie aux etudiants',
    'category': 'Education',
    'depends': ['base', 'mail'],
    'external_dependencies': {'python': ['pypdf']},
    'data': [
        'security/ensiasd_security.xml',
        'security/ir.access.csv',
        'views/course_material_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
