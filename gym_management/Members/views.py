from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm

def member_list(request):
    members = Member.objects.all()
    return render(request, 'Members/member_list.html', {'members': members})

def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = MemberForm()
    return render(request, 'Members/member_form.html', {'form': form, 'title': 'Add Member'})

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = MemberForm(instance=member)
    return render(request, 'Members/member_form.html', {'form': form, 'title': 'Edit Member'})

def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect('member_list')
    return render(request, 'Members/member_confirm_delete.html', {'member': member})
