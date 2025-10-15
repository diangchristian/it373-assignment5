from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body']
    
    def clean_title(self):
        t = self.cleaned_data['title']
        if "test" in t.lower():
            raise forms.ValidationError("Title cannot contain the word 'test'.")
        if len(t) < 3:
            raise forms.ValidationError('Title too short.')
        return t
    
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
    
    def clean_body(self):
        b = self.cleaned_data['text']
        if len(b) < 5:
            raise forms.ValidationError('Comment too short.')
        return b

