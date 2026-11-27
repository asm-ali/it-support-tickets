import logging

from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TicketEditForm, TicketForm
from .models import Ticket

logger = logging.getLogger(__name__)


def ticket_list(request):
    tickets = Ticket.objects.all()
    current_status = request.GET.get("status", "")
    q = request.GET.get("q", "").strip()

    if current_status in Ticket.Status.values:
        tickets = tickets.filter(status=current_status)
    else:
        current_status = ""
    if q:
        tickets = tickets.filter(
            Q(title__icontains=q) | Q(description__icontains=q)
        )

    filters = [
        {
            "value": "",
            "label": "Барлығы",
            "count": Ticket.objects.count(),
            "active": current_status == "",
        }
    ]
    for value, label in Ticket.Status.choices:
        filters.append(
            {
                "value": value,
                "label": label,
                "count": Ticket.objects.filter(status=value).count(),
                "active": current_status == value,
            }
        )

    return render(
        request,
        "tickets/ticket_list.html",
        {
            "tickets": tickets,
            "filters": filters,
            "q": q,
            "current_status": current_status,
        },
    )


def ticket_create(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save()  # мәртебе әдепкі бойынша «Жаңа»
            logger.info("Өтінім сақталды: id=%s", ticket.pk)
            messages.success(request, "Өтінім сәтті сақталды.")
            return redirect("ticket_detail", pk=ticket.pk)
        # Құпия мәндер мен толық сипаттама журналға жазылмайды
        logger.warning(
            "Өтінім формасы тексеруден өтпеді: қате өрістер=%s",
            ", ".join(form.errors.keys()),
        )
    else:
        form = TicketForm()
    return render(
        request,
        "tickets/ticket_form.html",
        {"form": form, "heading": "Жаңа өтінім", "submit_label": "Өтінімді жіберу"},
    )


def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, "tickets/ticket_detail.html", {"ticket": ticket})


def ticket_update(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == "POST":
        form = TicketEditForm(request.POST, instance=ticket)
        if form.is_valid():
            ticket = form.save()
            logger.info("Өтінім жаңартылды: id=%s", ticket.pk)
            messages.success(request, "Өзгерістер сақталды.")
            return redirect("ticket_detail", pk=ticket.pk)
        logger.warning(
            "Өтінім формасы тексеруден өтпеді: қате өрістер=%s",
            ", ".join(form.errors.keys()),
        )
    else:
        form = TicketEditForm(instance=ticket)
    return render(
        request,
        "tickets/ticket_form.html",
        {
            "form": form,
            "heading": f"Өтінімді өзгерту #{ticket.pk}",
            "submit_label": "Сақтау",
            "ticket": ticket,
        },
    )


def ticket_delete(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == "POST":
        ticket_id = ticket.pk
        ticket.delete()
        logger.info("Өтінім жойылды: id=%s", ticket_id)
        messages.success(request, "Өтінім жойылды.")
        return redirect("ticket_list")
    return render(request, "tickets/ticket_confirm_delete.html", {"ticket": ticket})


@require_POST
def ticket_set_status(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    new_status = request.POST.get("status", "")
    if new_status in Ticket.Status.values:
        ticket.status = new_status
        ticket.save(update_fields=["status", "updated_at"])
        logger.info("Өтінім мәртебесі өзгерді: id=%s, мәртебе=%s", ticket.pk, new_status)
        messages.success(request, "Мәртебе жаңартылды.")
    else:
        logger.warning("Қате мәртебе жіберілді: id=%s", ticket.pk)
        messages.error(request, "Қате мәртебе.")
    return redirect("ticket_detail", pk=ticket.pk)
