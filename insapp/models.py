from django.db import models

# Create your models here.
class feedbackdata(models.Model):
    name = models.CharField(max_length=20)
    rating = models.CharField(max_length=1)
    comment = models.CharField(max_length=100)
    date_now = models.DateTimeField(auto_now_add = True)

class CourseData(models.Model):
    course_id = models.IntegerField()
    course_name = models.CharField(max_length=20)
    course_start_date = models.DateField(max_length=20)
    course_duration = models.CharField(max_length=20)
    course_fee = models.IntegerField()
    course_timings = models.CharField(max_length=20)
    faculty_name = models.CharField(max_length=20)

