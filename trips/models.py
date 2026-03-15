from django.db import models

from project.mixins.models import PKMixin


class Project(PKMixin):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def update_status(self):
        places = self.places.all()
        if places.exists() and all(place.is_visited for place in places):
            self.is_completed = True
        else:
            self.is_completed = False
        self.save()

    def __str__(self):
        return self.name


class ProjectPlace(PKMixin):
    project = models.ForeignKey(
        Project,
        related_name='places',
        on_delete=models.CASCADE
    )
    external_id = models.IntegerField()
    notes = models.TextField(blank=True, null=True)
    is_visited = models.BooleanField(default=False)

    class Meta:
        unique_together = ('project', 'external_id')

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.project.update_status()

    def __str__(self):
        return f"Place {self.external_id} in {self.project.name}"
