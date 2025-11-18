from django.db import models
from django.utils.timezone import now
from django.contrib.auth.models import User
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum
#Create your models here.
SELECT_CATEGORY_CHOICES = [
    ("Food","Food"),
    ("Travel","Travel"),
    ("Shopping","Shopping"),
    ("Necessities","Necessities"),
    ("Entertainment","Entertainment"),
    ("Other","Other")
 ]
ADD_EXPENSE_CHOICES = [
     ("Expense","Expense"),
     ("Income","Income")
 ]
PROFESSION_CHOICES =[
    ("Employee","Employee"),
    ("Business","Business"),
    ("Student","Student"),
    ("Other","Other")
]
class BookDistribution(models.Model):
    user = models.ForeignKey(User,default = 1, on_delete=models.CASCADE)
    add_money = models.CharField(max_length = 10 , choices = ADD_EXPENSE_CHOICES )
    quantity = models.BigIntegerField()
    Date = models.DateField(default = now)
    Category = models.CharField( max_length = 20, choices = SELECT_CATEGORY_CHOICES , default ='Food')
    
    # Book-specific fields
    book_title = models.CharField(max_length = 500, null=True, blank=True)
    book_authors = models.CharField(max_length = 300, null=True, blank=True)
    book_publisher = models.CharField(max_length = 200, null=True, blank=True)
    book_category = models.CharField(max_length = 100, null=True, blank=True)
    book_id = models.CharField(max_length = 50, null=True, blank=True)
    
    def __str__(self):
        if self.book_title:
            return f"{self.book_title} - ${self.quantity} ({self.Date})"
        else:
            return f"{self.Category} - ${self.quantity} ({self.Date})"
    
    class Meta:
        db_table:'addmoney'
        verbose_name = 'Book Distribution'
        verbose_name_plural = 'Book Distributions'
        
class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    profession = models.CharField(max_length = 10, choices=PROFESSION_CHOICES)
    Savings = models.IntegerField( null=True, blank=True)
    income = models.BigIntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='profile_image',blank=True)
    def __str__(self):
       return self.user.username
   

