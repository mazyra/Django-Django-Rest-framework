from django import forms


class PersonalInformation(forms.Form):
    GENDERS = (
        ('m', 'Male'),
        ('f', 'Female')
    )
    gender = forms.ChoiceField(choices=GENDERS)
    full_name = forms.CharField()
    height = forms.IntegerField()
    age = forms.IntegerField()

    def clean_full_name(self):
        name = self.cleaned_data['full_name']
        if not 5 <= len(name) <= 60:
            raise forms.ValidationError("Error")
        elif not name.istitle():
            raise forms.ValidationError("Error")
        
        return name
    
    def clean_height(self):
        height = self.cleaned_data['height']
        if not 70 <= height <= 250:
            raise forms.ValidationError("Error")
        
        return height
    
    def clean_age(self):
        age = self.cleaned_data['age']
        if not 14 <= age <= 99:
            raise forms.ValidationError("Error")
        
        return age
