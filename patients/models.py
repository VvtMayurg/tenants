from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField()




class Medication(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="medications")
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50, blank=True, null=True)




class Allergy(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="allergies")
    name = models.CharField(max_length=100)
    severity = models.CharField(max_length=50, blank=True, null=True)

