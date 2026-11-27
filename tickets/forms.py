from django import forms

from .models import Ticket


class TicketForm(forms.ModelForm):
    """Жаңа өтінім: тақырып, сипаттама, басымдық. Мәртебе автоматты түрде «Жаңа»."""

    class Meta:
        model = Ticket
        fields = ["title", "description", "priority"]
        labels = {
            "title": "Тақырып",
            "description": "Сипаттама",
            "priority": "Басымдық",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Мысалы: Принтер жұмыс істемейді"}),
            "description": forms.Textarea(attrs={"rows": 6, "placeholder": "Мәселені толығырақ сипаттаңыз"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 5:
            raise forms.ValidationError(
                "Тақырып кемінде 5 таңбадан тұруы керек."
            )
        return title


class TicketEditForm(TicketForm):
    """Өтінімді өңдеу: мәртебені де өзгертуге болады."""

    class Meta(TicketForm.Meta):
        fields = ["title", "description", "priority", "status"]
        labels = {**TicketForm.Meta.labels, "status": "Мәртебе"}
