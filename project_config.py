"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    41: project("Enterprise GRC Management Platform", "Maintain a business risk and obligation register.",
                [field("category", "Business category"), LIKELIHOOD, IMPACT, DATE, STATUS], "risk"),
}

# Additional workflow fields
PROJECTS[41]["fields"].extend([
    field('response', 'Risk response', 'select', ('Monitor', 'Mitigate', 'Accept', 'Transfer'), 'Monitor'),
    field('action', 'Treatment action', 'long', (), ''),
])
