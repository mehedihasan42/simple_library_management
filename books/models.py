from django.db import models

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()

    def __str__(self):

        return self.name

class Books(models.Model):
    title = models.CharField(max_length=100)
    publish_date = models.DateField()
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')    

    def __str__(self):
        
        return self.title
    