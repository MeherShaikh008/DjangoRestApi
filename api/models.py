from django.db import models

# Create your models here.

#Creating Company Model

class Company(models.Model):
    Company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    about = models.TextField()
    type = models.CharField(max_length=100 ,choices=
                            (('IT','IT'),
                            ('Non IT','Non IT'),
                            ('Mobile phone','Mobile phone')
                            ))
    added_date=models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name + ' / ' + self.location
    
    
# creating Employee Model

class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=20)
    address = models.TextField()
    phone = models.CharField(max_length=10)
    about = models.TextField()
    position = models.CharField(max_length=50, choices=(
        ('Manager','Manager'),
        ('Software Developer','SD'),
        ('Project Leader','pl')
        ))
    company = models.ForeignKey(Company,on_delete=models.CASCADE)