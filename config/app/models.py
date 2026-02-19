from django.db import models


class ServiceCategory(models.Model):
    title=models.CharField(max_length=255)
    description=models.TextField(blank=True,null=True)

    def __str__(self):
        return self.title

class Mechanic(models.Model):
    full_name=models.CharField(max_length=255)
    experience_year=models.IntegerField()
    phone=models.CharField(max_length=255)
    image=models.ImageField(upload_to='image/',blank=True,null=True)
    is_active=models.BooleanField(default=False)

    def __str__(self):
        return self.full_name

class Service(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    is_available=models.BooleanField(default=False)
    servicecategory=models.ForeignKey(ServiceCategory,on_delete=models.CASCADE)
    mechanic=models.ForeignKey(Mechanic,on_delete=models.CASCADE)

    def __str__(self):
        return self.title