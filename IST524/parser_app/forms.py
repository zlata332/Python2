
from django import forms
from . import models, parser_rawg


class ParserForm(forms.Form):

    MEDIA_CHOICES = (
        ('rawg', 'RAWG'),
    )

    media_type = forms.ChoiceField(
        choices=MEDIA_CHOICES
    )

    def parser_data(self):
        if self.cleaned_data['media_type'] == 'rawg':

            rawg_file = parser_rawg.parsing_rawg()

            count = 0

            for game in rawg_file:
                obj, created = models.RawgModel.objects.get_or_create(
                    title=game['title'],
                    defaults={
                        'image': game['image']
                    }
                )

                if created:
                    count += 1

            return count
