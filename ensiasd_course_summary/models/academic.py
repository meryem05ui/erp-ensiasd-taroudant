"""Academic records required for the ENSIASD migration project (Odoo 20)."""
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class AcademicProgram(models.Model):
    _name = 'ensiasd.program'
    _description = 'Filiere ENSIASD'
    _order = 'code'
    name = fields.Char(required=True)
    code = fields.Char(required=True, index=True)
    active = fields.Boolean(default=True)
    student_ids = fields.One2many('ensiasd.student', 'program_id')
    course_ids = fields.Many2many('ensiasd.course', string='Modules')
    _sql_constraints = [('program_code_unique', 'unique(code)', 'Le code de filiere doit etre unique.')]

class AcademicStudent(models.Model):
    _name = 'ensiasd.student'
    _description = 'Etudiant ENSIASD'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'student_number'
    name = fields.Char(required=True, tracking=True)
    student_number = fields.Char(required=True, index=True, tracking=True)
    email = fields.Char(tracking=True)
    phone = fields.Char(tracking=True)
    program_id = fields.Many2one('ensiasd.program', required=True, ondelete='restrict', tracking=True)
    partner_id = fields.Many2one('res.partner', string='Contact', ondelete='set null')
    grade_ids = fields.One2many('ensiasd.grade', 'student_id', string='Notes')
    active = fields.Boolean(default=True)
    _sql_constraints = [('student_number_unique', 'unique(student_number)', "Le numero d'etudiant doit etre unique.")]

class AcademicTeacher(models.Model):
    _name = 'ensiasd.teacher'
    _description = 'Professeur ENSIASD'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'
    name = fields.Char(required=True, tracking=True)
    employee_id = fields.Many2one('hr.employee', string='Employe Odoo', ondelete='set null')
    email = fields.Char(tracking=True)
    phone = fields.Char(tracking=True)
    course_ids = fields.Many2many('ensiasd.course', string='Modules enseignes')
    active = fields.Boolean(default=True)

class AcademicCourse(models.Model):
    _name = 'ensiasd.course'
    _description = 'Module ENSIASD'
    _order = 'code'
    name = fields.Char(required=True)
    code = fields.Char(required=True, index=True)
    coefficient = fields.Float(default=1.0, required=True)
    program_ids = fields.Many2many('ensiasd.program', string='Filieres')
    teacher_ids = fields.Many2many('ensiasd.teacher', string='Professeurs')
    material_ids = fields.One2many('ensiasd.course.material', 'course_id', string='Supports')
    _sql_constraints = [('course_code_unique', 'unique(code)', 'Le code de module doit etre unique.')]

class AcademicSchedule(models.Model):
    _name = 'ensiasd.schedule'
    _description = "Creneau d'enseignement"
    _order = 'start_datetime'
    name = fields.Char(compute='_compute_name', store=True)
    course_id = fields.Many2one('ensiasd.course', required=True, ondelete='cascade')
    teacher_id = fields.Many2one('ensiasd.teacher', required=True, ondelete='restrict')
    program_id = fields.Many2one('ensiasd.program', required=True, ondelete='restrict')
    start_datetime = fields.Datetime(required=True)
    end_datetime = fields.Datetime(required=True)
    room = fields.Char()
    calendar_event_id = fields.Many2one('calendar.event', string='Evenement Calendrier', ondelete='set null')
    @api.depends('course_id', 'program_id', 'start_datetime')
    def _compute_name(self):
        for record in self:
            record.name = '%s - %s - %s' % (record.course_id.display_name or '', record.program_id.display_name or '', record.start_datetime or '')
    @api.constrains('start_datetime', 'end_datetime')
    def _check_dates(self):
        for record in self:
            if record.start_datetime and record.end_datetime and record.end_datetime <= record.start_datetime:
                raise ValidationError(_("La fin du creneau doit etre posterieure au debut."))

class AcademicAssessment(models.Model):
    _name = 'ensiasd.assessment'
    _description = 'Controle ou examen'
    _order = 'date desc'
    name = fields.Char(required=True)
    assessment_type = fields.Selection([('control', 'Controle'), ('exam', 'Examen')], required=True, default='control')
    course_id = fields.Many2one('ensiasd.course', required=True, ondelete='cascade')
    program_id = fields.Many2one('ensiasd.program', required=True, ondelete='restrict')
    date = fields.Datetime(required=True)
    supervisor_ids = fields.Many2many('ensiasd.teacher', string='Professeurs surveillants')
    grade_ids = fields.One2many('ensiasd.grade', 'assessment_id')

class AcademicGrade(models.Model):
    _name = 'ensiasd.grade'
    _description = 'Note etudiant'
    _order = 'student_id, assessment_id'
    student_id = fields.Many2one('ensiasd.student', required=True, ondelete='cascade')
    assessment_id = fields.Many2one('ensiasd.assessment', required=True, ondelete='cascade')
    score = fields.Float(required=True)
    final_score = fields.Float(compute='_compute_final_score', store=True)
    @api.depends('student_id', 'assessment_id.course_id')
    def _compute_final_score(self):
        for record in self:
            domain = [('student_id', '=', record.student_id.id), ('assessment_id.course_id', '=', record.assessment_id.course_id.id)]
            grades = self.search(domain)
            record.final_score = sum(grades.mapped('score')) / len(grades) if grades else 0.0
    @api.constrains('score')
    def _check_score(self):
        for record in self:
            if not 0 <= record.score <= 20:
                raise ValidationError(_('La note doit etre comprise entre 0 et 20.'))
