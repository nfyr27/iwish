from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm, WishListCreationForm
from django.contrib.auth import login
from django.http import HttpResponse
from .models import CustomUser, Wish
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect


@login_required()

def wish_list(request):
    user = request.user
    wishes = Wish.objects.filter(user=user)
    return render(request, "wish_list.html", {"wishes":wishes, "user":user})

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("wish_list")
    else:
        form = CustomUserCreationForm()
    return render(request, "registration/register.html", {"form":form})

@login_required()
def add_wish(request):
    if request.method == "POST":
        form = WishListCreationForm(request.POST, request.FILES)
        if form.is_valid():
            wish = form.save(commit=False)
            wish.user = request.user
            wish.save()
            return redirect("wish_list")
    else:
        form = WishListCreationForm()
    return render(request, "add_wish.html", {"form":form})


def public_wish_list(request, user_id):
    user = CustomUser.objects.get(id=user_id)
    wishes = Wish.objects.filter(user=user)
    return render(request, "public_wish_list.html", {"wishes":wishes, "user":user})

def delete_wish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id)
    if request.method == "POST":
        if wish.user == request.user:
            wish.delete()
            redirect("wish_list")

    return render(request, "confirm_delete.html", {"wish": wish})
