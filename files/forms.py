from django import forms


class ShareForm(forms.Form):
    SHARE_CHOICES = [
        ('file', 'Upload File'),
        ('photo', 'Upload Photo'),
        ('url', 'Share URL'),
    ]
    
    share_type = forms.ChoiceField(
        choices=SHARE_CHOICES,
        widget=forms.RadioSelect,
        initial='file'
    )
    file = forms.FileField(required=False)
    photo = forms.ImageField(required=False)
    url = forms.URLField(required=False)


class AccessCodeForm(forms.Form):
    access_code = forms.CharField(
        max_length=4,
        min_length=4,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter 4-digit code',
            'class': 'form-control'
        })
    )
