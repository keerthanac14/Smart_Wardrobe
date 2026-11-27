from django import forms
from .models import Clothing, Profile

class ClothingForm(forms.ModelForm):
    class Meta:
        model = Clothing
        fields = [
            "name",
            "category",
            "color",
            "occasion",
            "image_url",
        ]


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['profile_image']
        
        widgets = {
            'profile_image': forms.FileInput()
        }

    def clean_profile_image(self):

        image = self.cleaned_data.get('profile_image')

        if image:

            allowed_extensions = ['jpg', 'jpeg', 'png']

            extension = image.name.split('.')[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    "Only JPG, JPEG and PNG images are allowed."
                )

            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image size must not exceed 2 MB."
                )

        return image
