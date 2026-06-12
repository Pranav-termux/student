from django.forms import ModelForm
from myapp.models import *

class Studentform(ModelForm):
    class Meta:
        model = Student
        fields = '__all__'