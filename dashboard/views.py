from django.shortcuts import render, redirect, get_object_or_404
from blogs.models import Category,Blogs
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
@login_required(login_url='login')
def dashboard(request):
    category_counts = Category.objects.all().count()
    blogs_counts = Blogs.objects.all().count()
    context = {
        'category_counts':category_counts,
        'blogs_counts': blogs_counts

    }
    return render(request, 'dashboard/dashboard.html', context)




def categories(request):
    return render(request, 'dashboard/categories.html')




@login_required(login_url='login')
def add_categories(request):
    if request.method == "POST":
        category_name = request.POST.get('title', '').strip()

        if not category_name:
            messages.error(request, "Category name cannot be empty.")
            return render(request, 'dashboard/add_categories.html')

        if Category.objects.filter(category_name__iexact=category_name).exists():
            messages.error(request, "Category already exists.")
            return render(request, 'dashboard/add_categories.html')

        Category.objects.create(category_name=category_name)
        messages.success(request, "Category added successfully.")
        return render(request, 'dashboard/add_categories.html')

    # GET request → no message
    return render(request, 'dashboard/add_categories.html')




@login_required(login_url='login')
def edit_category(request, id):
    category = get_object_or_404(Category, id=id)

    if request.method == "POST":
        category_name = request.POST.get('title', '').strip()

        if not category_name:
            messages.error(request, "Category name cannot be empty.")
            return render(request, 'dashboard/edit_categories.html', {
                'category': category
            })

        # prevent duplicate names (excluding current category)
        if Category.objects.filter(category_name__iexact=category_name).exclude(id=id).exists():
            messages.error(request, "Category already exists.")
            return render(request, 'dashboard/edit_categories.html', {
                'category': category
            })

        category.category_name = category_name
        category.save()

        messages.success(request, "Category updated successfully.")
        return redirect('categories')

    return render(request, 'dashboard/edit_categories.html', {
        'category': category
    })


@login_required(login_url='login')
def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('categories')




@login_required(login_url='login')
def posts(request):
    posts = Blogs.objects.select_related('category', 'author').order_by('-id')

    context = {
        'posts': posts
    }
    return render(request, 'dashboard/posts.html', context)


@login_required(login_url='login')
def add_post(request):
    categories = Category.objects.all()

    if request.method == "POST":
        title = request.POST.get('title')
        category_id = request.POST.get('category')
        image = request.FILES.get('blog_image')
        short_description = request.POST.get('short_description')

        if not title or not category_id or not short_description:
            messages.error(request, "All fields are required.")
            return render(request, 'dashboard/add_post.html', {
                'categories': categories
            })

        Blogs.objects.create(
            title=title,
            category_id=category_id,
            blog_image=image,
            short_description=short_description,
            author=request.user,
            status='draft'  # or published
        )

        messages.success(request, "Post added successfully.")
        return redirect('posts')

    return render(request, 'dashboard/add_post.html', {
        'categories': categories
    })


@login_required(login_url='login')
def edit_post(request, id):
    post = Blogs.objects.get(id=id)
    categories = Category.objects.all()

    if request.method == "POST":
        post.title = request.POST.get('title')
        post.category_id = request.POST.get('category')
        post.short_description = request.POST.get('short_description')

        if request.FILES.get('blog_image'):
            post.blog_image = request.FILES.get('blog_image')

        post.save()
        messages.success(request, "Post updated successfully.")
        return redirect('posts')

    return render(request, 'dashboard/edit_post.html', {
        'post': post,
        'categories': categories
    })


@login_required(login_url='login')
def delete_post(request, id):
    post = Blogs.objects.get(id=id)
    post.delete()
    messages.success(request, "Post deleted successfully.")
    return redirect('posts')