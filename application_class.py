class Application:
    application_fields = ['company', 'position', 'job_link', 'date_applied', 'required_skills', 'status', 'notes']

    def __init__(self, company, position, job_link, date_applied, required_skills, status, notes=''):
        if company == '' or position == '' or job_link == '' or date_applied == '' or required_skills == [''] or status == '':
            raise ValueError("Required application fields cannot be left blank.")

        self.company = company
        self.position = position
        self.job_link = job_link
        self.date_applied = date_applied
        self.required_skills = required_skills
        self.status = status
        self.notes = notes