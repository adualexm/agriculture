from django.db import models

# Create your models here.
class catagory(models.Model):
    catagory_type = models.CharField(max_length=50, unique=True)

    def _str_(self):
        return self.catagory_type
    

class Farm(models.Model):
    farm_name = models.CharField(max_length=50)
    farmer_name = models.CharField(max_length=25)
    region = models.CharField(max_length=40)
    hectares = models.DecimalField(max_digits=6, decimal_places=2)
    soil_type = models.CharField(max_length=50,null=True)
    main_crop = models.CharField(max_length=50,null=True)
    irrigation_type = models.CharField(max_length=50,null=True)
    established_year = models.IntegerField(null=True)
    image=models.ImageField(null=True)
    farm_cat=models.ForeignKey(catagory,on_delete=models.SET_NULL,null=True)
   
 
    def _str_(self):
        return self.farm_name
    


   
    