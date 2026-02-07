from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet
from .models import Patient, Doctor, Appointment
from .serializers import (
    PatientSerializer,
    DoctorSerializer,
    AppointmentSerializer
)

class PatientViewSet(ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer


class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
