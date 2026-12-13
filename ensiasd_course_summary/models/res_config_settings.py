from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    ensiasd_ollama_model = fields.Char(
        string='Modele Ollama', default='gemma3:4b',
        config_parameter='ensiasd_course_summary.ollama_model')
    ensiasd_ollama_endpoint = fields.Char(
        string='Adresse Ollama', default='http://127.0.0.1:11434/api/chat',
        config_parameter='ensiasd_course_summary.ollama_endpoint')
