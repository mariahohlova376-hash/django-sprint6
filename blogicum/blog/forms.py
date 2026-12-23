from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')


class PostForm(forms.ModelForm):
    hide = forms.BooleanField(
        required=False,
        label='Скрыть пост',
        help_text='Поставьте галочку, чтобы скрыть публикацию.',
    )

    class Meta:
        model = Post
        fields = (
            'title', 'text', 'pub_date', 'location', 'category',
            'image',
        )
        widgets = {
            'pub_date': forms.TextInput(attrs={'id': 'id_pub_date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pub_date'].input_formats = ('%Y-%m-%d %H:%M',)
        if not self.instance.pk:
            self.fields['pub_date'].initial = (
                timezone.localtime().strftime('%Y-%m-%d %H:%M')
            )
            self.fields['hide'].initial = False
        else:
            self.fields['hide'].initial = not self.instance.is_published


    def clean_pub_date(self):
        pub_date = self.cleaned_data.get('pub_date')
        if pub_date is None or self.instance.pk:
            return pub_date
        today = timezone.localtime().replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        if pub_date < today:
            raise forms.ValidationError(
                'Нельзя публиковать пост в прошлом.'
            )
        return pub_date

    def save(self, commit=True):
        post = super().save(commit=False)
        post.is_published = not self.cleaned_data.get('hide', False)
        if commit:
            post.save()
        return post


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
