
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from .models import About, Person, Blog, Comment
from .forms import ContactForm, CommentForm, SubscribeForm
from django.contrib import messages


def index(request):
    blogs = Blog.objects.all()
    form = SubscribeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    context = {
        'blogs': blogs,
        'form': form,
    }
    return render(request, 'index.html', context)


def article(request):
    form = SubscribeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')

    # Bu qatorlar if blokidan TASHQARIDA bo'lishi kerak
    blogs = Blog.objects.all().order_by('-id')
    p = Paginator(blogs, 1)
    page = request.GET.get('page')
    blogs = p.get_page(page)  # get_page o'rniga p.get_page

    context = {
        'blogs': blogs,
        'form': form,
    }
    return render(request, 'blog.html', context)


def details(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    form = CommentForm(request.POST or None)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.blog = blog
        comment.save()
        return redirect('details', pk=pk)

    context = {
        'blog': blog,
        'form': form,
    }
    return render(request, 'blog-single.html', context)


def about(request):
    about = About.objects.all()
    person = Person.objects.all()
    form = SubscribeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    context = {
        'about': about,
        'person': person,
        'form': form,
    }
    return render(request, 'about.html', context)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Ma'lumotlarni saqlash (agar Contact modeli bo'lsa)
        # Contact.objects.create(name=name, email=email, subject=subject, message=message)

        messages.success(request, 'Xabaringiz muvaffaqiyatli yuborildi!')
        return redirect('contact')

    return render(request, 'contact.html')