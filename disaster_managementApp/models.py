from django.db import models

# Create your models here.

class Login(models.Model):
    Username = models.CharField(max_length=100)
    Password = models.CharField(max_length=100)
    Type = models.CharField(max_length=100)

class Complaint(models.Model):
    LOGIN =models.ForeignKey(Login, on_delete=models.CASCADE)
    Complaint =models.CharField(max_length=100)
    Date =models.DateField()
    Reply =models.CharField(max_length=100)


class Camp(models.Model):
    Camp_Name =models.CharField(max_length=100)
    Place =models.CharField(max_length=100)
    Post =models.CharField(max_length=100)
    Pin =models.CharField(max_length=100)
    Phone=models.BigIntegerField()
    Latitude =models.CharField(max_length=100)
    Longitude =models.CharField(max_length=100)
    Email =models.CharField(max_length=100)

class Camp_coordinator(models.Model):
    LOGIN =models.ForeignKey(Login, on_delete=models.CASCADE)
    Camp =models.ForeignKey(Camp, on_delete=models.CASCADE)
    First_name =models.CharField(max_length=100)
    Last_name =models.CharField(max_length=100)
    Phone =models.BigIntegerField()
    Place =models.CharField(max_length=100)
    Post =models.CharField(max_length=100)
    Pin =models.CharField(max_length=100)
    Gender =models.CharField(max_length=100)
    Email =models.CharField(max_length=100)
    DOB =models.DateField()

class Public(models.Model):
    LOGIN =models.ForeignKey(Login, on_delete=models.CASCADE)
    First_name =models.CharField(max_length=100)
    Last_name =models.CharField(max_length=100)
    Phone =models.BigIntegerField()
    Age =models.CharField(max_length=100)
    Gender =models.CharField(max_length=100)
    Email =models.CharField(max_length=100)
    Place =models.CharField(max_length=100)
    Post =models.CharField(max_length=100)
    Pin =models.CharField(max_length=100)

class Member(models.Model):
    Camp_coordinator =models.ForeignKey(Camp_coordinator, on_delete=models.CASCADE)
    First_name =models.CharField(max_length=100)
    Last_name=models.CharField(max_length=100)
    Phone =models.BigIntegerField()
    Age =models.CharField(max_length=100)
    Gender =models.CharField(max_length=100)
    Aadhar_id =models.FileField()
    Image =models.FileField()


class Guildline(models.Model):
    Camp =models.ForeignKey(Camp,on_delete=models.CASCADE)
    Guildline = models.CharField(max_length=100)
    Date = models.DateField()
    Time = models.CharField(max_length=100)

class Notification(models.Model):
    Notification = models.CharField(max_length=100)
    Date = models.DateField()
    Time = models.DateField()

class Emergency_response_team(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    Camp = models.ForeignKey(Camp, on_delete=models.CASCADE)
    Groupname = models.CharField(max_length=100)
    Phoneno1 = models.BigIntegerField()
    Phoneno2 = models.BigIntegerField()
    Leadername =models.CharField(max_length=100)
    Email =models.CharField(max_length=100)


class Emergency_request(models.Model):
    Public =models.ForeignKey(Public,on_delete=models.CASCADE)
    Request = models.CharField(max_length=100)
    Status = models.CharField(max_length=100)
    Date = models.DateField()
    Time = models.DateTimeField()
    Latitude = models.CharField(max_length=100)
    Longitude =models.CharField(max_length=100)

class Volunteer(models.Model):
    LOGIN =models.ForeignKey(Login, on_delete=models.CASCADE)
    Name =models.CharField(max_length=100)
    Phone =models.BigIntegerField()
    Email =models.CharField(max_length=100)
    Gender =models.CharField(max_length=100)
    Address =models.CharField(max_length=100)
    Place =models.CharField(max_length=100)
    Post =models.CharField(max_length=100)
    Pin =models.CharField(max_length=100)


class Stock(models.Model):
    Camp_coordinator = models.ForeignKey(Camp_coordinator, on_delete=models.CASCADE)
    Category = models.CharField(max_length=100)
    Product_name =models.CharField(max_length=100)
    Quantity =models.CharField(max_length=100)
    Image =models.FileField()

class Needs(models.Model):
    Product = models.ForeignKey(Stock, on_delete=models.CASCADE)
    Camp =models.ForeignKey(Camp, on_delete=models.CASCADE)
    Quantity =models.CharField(max_length=100)
    Date =models.DateField()
    Status =models.CharField(max_length=100)

class Medical_request(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    Request = models.CharField(max_length=100)
    Date =models.DateField()
    Status =models.CharField(max_length=100)

class Goods(models.Model):
    Public = models.ForeignKey(Public, on_delete=models.CASCADE)
    NEEDS = models.ForeignKey(Needs, on_delete=models.CASCADE)
    Quantity = models.CharField(max_length=100)
    Date =models.DateField()
    status=models.CharField(max_length=20,default="pending")


class Manage_goods(models.Model):
    Volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    GOODS = models.ForeignKey(Goods, on_delete=models.CASCADE)
    Status = models.CharField(max_length=100)
    Date = models.DateField()


class Medical_support(models.Model):
    Camp_coordinator= models.ForeignKey(Camp_coordinator, on_delete=models.CASCADE)
    Medical_need = models.CharField(max_length=100)
    Details = models.CharField(max_length=100)
    Date = models.DateField()

class Services(models.Model):
    Volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    Service = models.CharField(max_length=100)
    Status = models.CharField(max_length=100)

class Location(models.Model):
    Latitude = models.CharField(max_length=100)
    Longitude = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)


class Disaster_Alert(models.Model):
    emergency_response_team= models.ForeignKey(Emergency_response_team, on_delete=models.CASCADE)
    Alert = models.CharField(max_length=100)
    Date = models.DateField()
    Latitude = models.FloatField()
    Longitude = models.FloatField()

