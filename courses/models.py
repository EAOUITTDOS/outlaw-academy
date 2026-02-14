from django.db import models

# Create your models here.


class Course(models.Model):
	title = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True)
	description = models.TextField(blank=True)
	level = models.CharField(max_length=50, blank=True)
	duration = models.CharField(max_length=50, blank=True)
	video_url = models.URLField(blank=True, help_text='External video URL (YouTube, Vimeo) or direct video file URL')
	video_file = models.FileField(upload_to='videos/', blank=True, null=True)
	price = models.DecimalField(max_digits=6, decimal_places=2, default=7.99, help_text='Course price in USD')
	cashtag_primary = models.CharField(max_length=50, default='$JesseJamesUnlimited', blank=True)
	cashtag_secondary = models.CharField(max_length=50, default='$jessejamesunlimited2', blank=True)
	published = models.BooleanField(default=True)
	created = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created']

	def __str__(self):
		return self.title


class Lesson(models.Model):
	course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
	title = models.CharField(max_length=200)
	content = models.TextField(help_text='HTML allowed - use for rich formatting')
	video_id = models.CharField(max_length=100, blank=True, help_text='YouTube video ID or custom video identifier')
	order = models.PositiveIntegerField(default=0)
	is_locked = models.BooleanField(default=True)
	created = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['order']

	def __str__(self):
		return f"{self.course.title} - {self.title}"
