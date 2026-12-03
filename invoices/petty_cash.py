"""Petty Cash: debit (cash out) and credit (cash in) entries with running balance."""
from datetime import date
from decimal import Decimal

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

from .models import PettyCash


class PettyCashForm(forms.ModelForm):
    class Meta:
        model = PettyCash
        fields = ["entry_date", "entry_type", "description", "category", "amount"]
        widgets = {
            "entry_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "entry_type": forms.Select(attrs={"class": "form-control"}),
            "description": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Tea / courier / stationery"}),
            "category": forms.TextInput(attrs={"class": "form-control", "placeholder": "optional"}),
            "amount": forms.NumberInput(attrs={"class": "form-control", "min": "0.01", "step": "0.01"}),
        }

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= Decimal("0"):
            raise forms.ValidationError("Amount 0 se zyada honi chahiye.")
        return amount


def _totals(qs):
    credit = qs.filter(entry_type=PettyCash.TYPE_CREDIT).aggregate(s=Sum("amount"))["s"] or Decimal("0")
    debit = qs.filter(entry_type=PettyCash.TYPE_DEBIT).aggregate(s=Sum("amount"))["s"] or Decimal("0")
    return credit, debit, credit - debit


@login_required
def petty_cash_view(request):
    all_entries = PettyCash.objects.filter(user=request.user)

    if request.method == "POST":
        form = PettyCashForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, "Petty cash entry save ho gayi.")
            return redirect("petty_cash")
    else:
        form = PettyCashForm(initial={"entry_date": date.today(), "entry_type": PettyCash.TYPE_DEBIT})

    # Optional month filter: ?month=YYYY-MM
    entries = all_entries
    month = request.GET.get("month")
    if month:
        try:
            y, m = month.split("-")
            entries = entries.filter(entry_date__year=int(y), entry_date__month=int(m))
        except ValueError:
            month = None

    total_credit, total_debit, _ = _totals(entries)
    _, _, balance = _totals(all_entries)  # balance hamesha overall

    return render(request, "invoices/petty_cash.html", {
        "form": form,
        "entries": entries,
        "total_credit": total_credit,
        "total_debit": total_debit,
        "balance": balance,
        "selected_month": month,
    })


@login_required
def delete_petty_cash(request, pk):
    entry = get_object_or_404(PettyCash, pk=pk, user=request.user)
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Entry delete ho gayi.")
    return redirect("petty_cash")
