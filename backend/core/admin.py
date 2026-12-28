from django.contrib import admin
from . import models

admin.site.register(models.Client)
admin.site.register(models.Job)
admin.site.register(models.Quote)
admin.site.register(models.QuoteItem)
admin.site.register(models.Workspace)
