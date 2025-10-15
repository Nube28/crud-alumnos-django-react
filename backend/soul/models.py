from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    birthday = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    #i think this is for sort the elements in the admin view
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['email']),
        ]

    def __str__(self):
        return f"{self.name} <{self.email}>"
    
class Subject(models.Model):
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=200)
    credit = models.DecimalField()
    description = models.TextField()

    class Meta:
        ordering = ['code']

    def __str__(self):
        return f"{self.code} - {self.name}"
    
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='grades')
    score = models.DecimalField(max_digits=4, decimal_places=2)
    period = models.CharField(max_length=20)
    date = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'subject', 'period')
        ordering = ['-date']
        indexes = [
            models.Index(fields=['student', 'subject', 'period']),
        ]

    def __str__(self):
        return f"{self.student} - {self.subject} : {self.score}"