from django.db import models




class Club(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Student(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    age = models.PositiveIntegerField(verbose_name="Возраст")
    group = models.CharField(max_length=50, verbose_name="Группа")
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    clubs = models.ManyToManyField(Club, blank=True)
   

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.group})"
    


class Group(models.Model):
    names = models.CharField(max_length=100)

    def __str__(self):
        return self.name
