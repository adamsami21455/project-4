from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required, user_passes_test

from .models import PCBuild, Component
from .forms import PCBuildForm, ComponentForm


def home(request):
    return render(request, "home.html")


def signup(request):
    if request.user.is_authenticated:
        return redirect("/dashboard")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/dashboard")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})


@login_required
def dashboard(request):
    return render(request, "dashboard.html")


@login_required
def pc_build_list(request):
    pc_builds = PCBuild.objects.filter(user=request.user)
    return render(request, "pc_build_list.html", {"pc_builds": pc_builds})


@login_required
def pc_build_details(request, id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)

    total_price = 0

    for component in pc_build.components.all():
        total_price += component.price

    remaining_budget = pc_build.budget - total_price

    categories = [
        'CPU',
        'GPU',
        'RAM',
        'Motherboard',
        'Storage',
        'Power Supply',
        'Case',
        'Cooling'
    ]
    selected_count = pc_build.components.count()

    return render(request, "pc_build_details.html", {
        "pc_build": pc_build,
        "total_price": total_price,
        "remaining_budget": remaining_budget,
        "categories": categories,
        "selected_count": selected_count
    })

@login_required
def pc_build_create(request):
    if request.method == "POST":
        form = PCBuildForm(request.POST)
        if form.is_valid():
            pc_build = form.save(commit=False)
            pc_build.user = request.user
            pc_build.save()
            return redirect("/builds")

    form = PCBuildForm()
    return render(request, "pc_build_form.html", {"form": form})


@login_required
def pc_build_update(request, id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)

    if request.method == "POST":
        form = PCBuildForm(request.POST, instance=pc_build)
        if form.is_valid():
            pc_build = form.save()
            return redirect("/builds")
    form = PCBuildForm(instance=pc_build)
    return render(request, "pc_build_form.html", {"form": form})


@login_required
def pc_build_delete(request, id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)
    pc_build.delete()
    return redirect("/builds")


@user_passes_test(lambda user: user.is_staff)
@user_passes_test(lambda user: user.is_staff)
def component_create(request):
    if request.method == "POST":
        form = ComponentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("component_list")

    else:
        form = ComponentForm()

    return render(request, "component_form.html", {"form": form})

@user_passes_test(lambda user: user.is_staff)
@login_required
def component_update(request, id):
    component = Component.objects.get(id=id)

    if request.method == "POST":
        form = ComponentForm(request.POST, instance=component)

        if form.is_valid():
            form.save()
            return redirect("component_list")

    else:
        form = ComponentForm(instance=component)

    return render(request, "component_form.html", {"form": form, "edit": True})

@login_required
def component_list(request):
    components = Component.objects.all()

    category = request.GET.get("category")
    search = request.GET.get("search")

    if category:
        components = components.filter(category=category)

    if search:
        components = components.filter(name__icontains=search)

    return render(
        request,
        "component_list.html",
        {"components": components, "category": category, "search": search},
    )

def component_select(request, id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)

    components = Component.objects.all()

    category = request.GET.get("category")
    search = request.GET.get("search")

    if category:
        components = components.filter(category=category)

    if search:
        components = components.filter(name__icontains=search)

    return render(request, "component_select.html", {
        "pc_build": pc_build,
        "components": components,
        "category": category,
        "search": search
    })
    
@login_required
def add_component(request, id, component_id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)
    component = Component.objects.get(id=component_id)

    if request.method == 'POST':

        old_components = pc_build.components.filter(
            category=component.category
        )

        for old_component in old_components:
            pc_build.components.remove(old_component)

        pc_build.components.add(component)

    return redirect('pc_build_details', id=pc_build.id)

@user_passes_test(lambda user: user.is_staff)
@login_required
def component_delete(request, id):
    component = Component.objects.get(id=id)

    if request.method == "POST":
        component.delete()
        return redirect("component_list")

    return redirect("component_list")

@login_required
def remove_component(request, id, component_id):
    pc_build = PCBuild.objects.get(id=id, user=request.user)
    component = Component.objects.get(id=component_id)

    if request.method == 'POST':
        pc_build.components.remove(component)

    return redirect('pc_build_details', id=pc_build.id)

