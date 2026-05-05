from django.db import models
from django.conf import settings

# what is a model - a blueprint that tells Django what table to create in the database
# why - every job listing needs to store the same set of information consistently

class Job(models.Model):

    # job status choices - controls what stage the job listing is at
    OPEN = 'open'
    CLOSED = 'closed'

    STATUS_CHOICES = [
        (OPEN, 'Open'),
        (CLOSED, 'Closed'),
    ]

    # who posted this job - links to the User model
    # why ForeignKey - one employer can post many jobs
    # on_delete=CASCADE means if the employer is deleted, their jobs are deleted too
    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # this is a string reference to the User model, works even if we change the User model later
        on_delete=models.CASCADE,
        related_name='posted_jobs'  # lets us do employer.posted_jobs.all() to get all their jobs
    )

    title = models.CharField(max_length=200)        # job title eg Software Engineer
    company = models.CharField(max_length=200)       # company name eg Google
    location = models.CharField(max_length=200)      # city or remote
    description = models.TextField()                 # full job description, no character limit
    requirements = models.TextField(blank=True)      # optional - skills needed
    salary = models.CharField(max_length=100, blank=True)  # optional - eg $80,000 - $100,000

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default=OPEN  # all new jobs start as open
    )

    # auto_now_add sets the date automatically when the job is first created
    # auto_now updates the date automatically every time the job is saved
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} at {self.company}"  # shows in Django admin eg "Engineer at Google"


class Application(models.Model):

    # application status choices
    PENDING = 'pending'
    REVIEWED = 'reviewed'
    ACCEPTED = 'accepted'
    REJECTED = 'rejected'

    STATUS_CHOICES = [
        (PENDING, 'Pending'),
        (REVIEWED, 'Reviewed'),
        (ACCEPTED, 'Accepted'),
        (REJECTED, 'Rejected'),
    ]

    # which veteran applied - links to User model
    veteran = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'  # lets us do veteran.applications.all()
    )

    # which job they applied to - links to Job model
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='applications'  # lets us do job.applications.all()
    )

    cover_letter = models.TextField(blank=True)  # optional message from veteran

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default=PENDING  # all new applications start as pending
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    # unique_together means one veteran can only apply to the same job once
    class Meta:
        unique_together = ['veteran', 'job']

    def __str__(self):
        return f"{self.veteran.username} applied to {self.job.title}"