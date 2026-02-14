from django.contrib import admin

from .models import Course, Lesson

# Register your models here.

class LessonInline(admin.TabularInline):
	model = Lesson
	fields = ('title', 'order', 'is_locked', 'video_id')
	extra = 1
	ordering = ('order',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
	list_display = ('title', 'level', 'duration', 'price', 'published', 'created')
	prepopulated_fields = {'slug': ('title',)}
	list_filter = ('published', 'level')
	search_fields = ('title', 'description')
	inlines = [LessonInline]
	fieldsets = (
		('Course Info', {'fields': ('title', 'slug', 'description', 'level', 'duration')}),
		('Media', {'fields': ('video_url', 'video_file')}),
		('Pricing & Donations', {'fields': ('price', 'cashtag_primary', 'cashtag_secondary')}),
		('Publishing', {'fields': ('published', 'created')}),
	)

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
	list_display = ('title', 'course', 'order', 'is_locked')
	list_filter = ('is_locked', 'course')
	search_fields = ('title', 'content')
	ordering = ('course', 'order')
	fieldsets = (
		('Lesson Info', {'fields': ('course', 'title', 'order', 'is_locked')}),
		('Content', {'fields': ('content', 'video_id')}),
	)
