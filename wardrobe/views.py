from django.shortcuts import render, redirect, get_object_or_404
from .models import Clothing
from .forms import ClothingForm

from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.views.decorators.http import require_POST

from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileForm

from django.core.paginator import Paginator

from django.contrib import messages

def home(request):
    clothes = Clothing.objects.all()

    context = {
        'username': 'Keerthana',
        'total_clothes': clothes.count(),
        'total_categories': clothes.values('category').distinct().count(),
        'clothes': clothes,
    }

    return render(request, 'wardrobe/home.html', context)


# READ: Display all clothes
def clothing_list(request):

    clothes = Clothing.objects.all().order_by('id')

    paginator = Paginator(clothes, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'clothes': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'wardrobe/clothing_list.html',
        context
    )



# CREATE: Add new clothes
def clothing_create(request):
    if request.method == "POST":
        form = ClothingForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Clothing item added successfully!")
            return redirect("clothing_list")
    else:
        form = ClothingForm()

    return render(
        request,
        "wardrobe/clothing_form.html",
        {"form": form, "title": "Add New Clothing"}
    )


# UPDATE: Edit existing clothes
def clothing_update(request, pk):
    clothing = get_object_or_404(Clothing, pk=pk)

    if request.method == "POST":
        form = ClothingForm(request.POST, instance=clothing)

        if form.is_valid():
            form.save()
            messages.success(request, "Clothing item updated successfully!")
            return redirect("clothing_list")
    else:
        form = ClothingForm(instance=clothing)

    return render(
        request,
        "wardrobe/clothing_form.html",
        {"form": form, "title": "Edit Clothing"}
    )


# DELETE: Delete clothes
def clothing_delete(request, pk):
    clothing = get_object_or_404(Clothing, pk=pk)

    if request.method == "POST":
        clothing.delete()
        messages.success(request, "Clothing item deleted successfully!")
        return redirect("clothing_list")

    return render(
        request,
        "wardrobe/clothing_confirm_delete.html",
        {"clothing": clothing}
    )


# SIGNUP

def signup_view(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'wardrobe/signup.html',
                  {'form': form})

#LOGIN

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(
        request,
        'wardrobe/login.html',
        {'form': form}
    )


# LOGOUT

@require_POST
def logout_view(request):

    logout(request)

    return redirect('login')



@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        if 'remove_image' in request.POST:

            if profile.profile_image:
                profile.profile_image.delete(save=False)
                profile.profile_image = None
                profile.save()

            return redirect('profile')

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'wardrobe/profile.html',
        {
            'form': form,
            'profile': profile
        }
    )


    
