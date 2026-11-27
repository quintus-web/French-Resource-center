from django import forms
from .models import Resource, BookCopy


class AddResourceForm(forms.ModelForm):
    author_first_name = forms.CharField(max_length=100, required=False, label="Author First Name")
    author_last_name = forms.CharField(max_length=100, required=False, label="Author Last Name")

    accession_number = forms.CharField(max_length=50, label="Accession Number",
                                       help_text="e.g. FR-BK-001")
    shelf_location = forms.CharField(max_length=60, required=False, label="Shelf Location")

    class Meta:
        model = Resource
        fields = ['title', 'level', 'category', 'language', 'publication_year', 'description', 'cover_image']


class EditResourceForm(forms.ModelForm):
    author_first_name = forms.CharField(max_length=100, required=False, label="Author First Name")
    author_last_name = forms.CharField(max_length=100, required=False, label="Author Last Name")

    class Meta:
        model = Resource
        fields = ['title', 'level', 'category', 'language', 'publication_year', 'description', 'cover_image']
