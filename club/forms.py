from django import forms
from .models import ClubEvent, DELFStudyResource, EventPhoto, ClubDocument, PodcastEpisode


class ClubEventForm(forms.ModelForm):
    class Meta:
        model = ClubEvent
        fields = ['title', 'event_type', 'date', 'start_time', 'location', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full text-sm border rounded-lg px-3 py-2',
                'placeholder': 'e.g. Concours d’Éloquence / French Debate'
            }),
            'event_type': forms.Select(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'location': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
        }


class DELFResourceForm(forms.ModelForm):
    class Meta:
        model = DELFStudyResource
        fields = ['title', 'level', 'skill', 'url', 'description', 'is_pinned']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': 'e.g. RFI Journal en français facile'}),
            'level': forms.Select(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'skill': forms.Select(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'url': forms.URLInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': 'https://...'}),
            'description': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': 'Recommended 10 min daily audio'}),
        }


class EventPhotoForm(forms.ModelForm):
    class Meta:
        model = EventPhoto
        fields = ['image', 'caption', 'event']
        widgets = {
            'caption': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': "e.g. Concours d'Éloquence winners 2026"}),
            'event': forms.Select(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
        }


class ClubDocumentForm(forms.ModelForm):
    class Meta:
        model = ClubDocument
        fields = ['title', 'category', 'description', 'file']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'category': forms.Select(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'description': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': 'Optional description'}),
        }


class PodcastEpisodeForm(forms.ModelForm):
    class Meta:
        model = PodcastEpisode
        fields = ['title', 'episode_number', 'description', 'audio_file', 'external_url', 'duration_minutes']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'episode_number': forms.NumberInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
            'external_url': forms.URLInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2', 'placeholder': 'https://open.spotify.com/...'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'w-full text-sm border rounded-lg px-3 py-2'}),
        }