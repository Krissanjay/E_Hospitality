from django import forms

from hospital_app.models import Appointment, Doctor, Location, Department, Resource, BillingStatement, HealthResource

from django import forms
from .models import Prescription
from .models import UserModel
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'date', 'time', 'reason','number']
        widgets = {

            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),

        }



class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['patient', 'medication_name', 'dosage', 'instructions', 'pharmacy_email']

    def __init__(self, *args, **kwargs):
        super(PrescriptionForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
            })


class PatientForm(forms.ModelForm):
    class Meta:
        model = UserModel
        fields = ['name','password','password1', 'gender', 'age', 'number', 'email']
        labels = {
            'name': 'Full Name',
            'password':'Password',
            'password1':'Confrim Password',
            'gender': 'Gender (M/F)',
            'age': 'Age in Years',
            'contact': 'Phone Number',
            'address': 'Home Address',
            'email': 'Email Address',
        }
    def __init__(self, *args, **kwargs):
        super(PatientForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name','specialization','password','password1', 'gender', 'age', 'number', 'email']
        labels = {
            'name': 'Full Name',
            'specialization': 'Specialization',
            'password': 'Password',
            'password1': 'Confirm Password',
            'gender': 'Gender (M/F)',
            'age': 'Age in Years',
            'contact': 'Phone Number',
            'email': 'Email Address',
        }


    def __init__(self, *args, **kwargs):
        super(DoctorForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = '__all__'
    def __init__(self, *args, **kwargs):
        super(LocationForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'
    def __init__(self, *args, **kwargs):
        super(DepartmentForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = '__all__'
    def __init__(self, *args, **kwargs):
        super(ResourceForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class AppointmentStatusForm(forms.ModelForm):
    class Meta:
        model=Appointment
        fields=['status']
        widgets={
            'status':forms.Select(attrs={'class':'form-select'})
        }

class BillingForm(forms.ModelForm):
    class Meta:
        model = BillingStatement
        fields=['user', 'date_issued', 'due_date', 'amount_due', 'description']
        widgets={
            'date_issued':forms.DateInput(attrs={'type':'date'}),
            'due_date':forms.DateInput(attrs={'type':'date'})
        }


    def __init__(self, *args, **kwargs):
        super(BillingForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })

class HealthResourceForm(forms.ModelForm):
    class Meta:
        model = HealthResource
        fields = ['title', 'description', 'category', 'resource_link']

    def __init__(self, *args, **kwargs):
        super(HealthResourceForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label}'
            })
