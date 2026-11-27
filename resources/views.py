from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AddResourceForm, EditResourceForm
from .models import Author, Resource, BookCopy


@login_required
def add_resource(request):
    if request.method == 'POST':
        form = AddResourceForm(request.POST, request.FILES)
        if form.is_valid():
            resource = form.save()
            first = form.cleaned_data.get('author_first_name', '').strip()
            last = form.cleaned_data.get('author_last_name', '').strip()
            if last:
                author, _ = Author.objects.get_or_create(last_name=last, first_name=first)
                resource.authors.add(author)
            accession = form.cleaned_data['accession_number'].strip().upper()
            shelf = form.cleaned_data.get('shelf_location', '').strip()
            BookCopy.objects.create(
                resource=resource,
                accession_number=accession,
                shelf_location=shelf,
                status='AVAILABLE',
            )
            messages.success(request, f"'{resource.title}' added successfully.")
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    return redirect('resources:catalogue')


def catalogue(request):
    qs = Resource.objects.select_related('publisher').prefetch_related('authors', 'copies')

    q = request.GET.get('q', '').strip()
    level = request.GET.get('level', '')
    category = request.GET.get('category', '')

    if q:
        qs = qs.filter(
            Q(title__icontains=q) |
            Q(authors__first_name__icontains=q) |
            Q(authors__last_name__icontains=q) |
            Q(publisher__name__icontains=q) |
            Q(copies__accession_number__icontains=q)
        ).distinct()
    if level:
        qs = qs.filter(level=level)
    if category:
        qs = qs.filter(category=category)

    context = {
        'resources': qs,
        'level_choices': Resource.LEVEL_CHOICES,
        'category_choices': Resource.CATEGORY_CHOICES,
        'q': q,
        'selected_level': level,
        'selected_category': category,
        'total': qs.count(),
    }
    return render(request, 'resources/catalogue.html', context)


@login_required
def edit_resource(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == 'POST':
        form = EditResourceForm(request.POST, request.FILES, instance=resource)
        if form.is_valid():
            resource = form.save()
            first = form.cleaned_data.get('author_first_name', '').strip()
            last = form.cleaned_data.get('author_last_name', '').strip()
            if last:
                author, _ = Author.objects.get_or_create(last_name=last, first_name=first)
                resource.authors.set([author])
            elif not last and not first:
                pass  # leave authors unchanged
            messages.success(request, f"'{resource.title}' updated successfully.")
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    return redirect('resources:resource_detail', pk=pk)


def resource_detail(request, pk):
    resource = get_object_or_404(
        Resource.objects.prefetch_related('copies', 'digital_files'),
        pk=pk
    )
    first_author = resource.authors.first()
    context = {
        'resource': resource,
        'available_copies': resource.copies.filter(status='AVAILABLE'),
        'other_copies': resource.copies.exclude(status='AVAILABLE'),
        'first_author': first_author,
        'level_choices': Resource.LEVEL_CHOICES,
        'category_choices': Resource.CATEGORY_CHOICES,
        'language_choices': Resource.LANGUAGE_CHOICES,
    }
    return render(request, 'resources/resource_detail.html', context)
