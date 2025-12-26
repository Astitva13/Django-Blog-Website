from django.shortcuts import render,get_object_or_404,redirect
from . models import Blogs, Category
from django.contrib.auth.forms import UserCreationForm 

def posts_by_category(request, category_id):
    # Fetch the post that belongs to the category with id category_id
    posts = Blogs.objects.filter(status='published', category = category_id)
    try:
        category = Category.objects.get(pk=category_id)
    except:
        category = get_object_or_404(Category, pk = category_id)
    
    context = {
        'posts' : posts,
        'category': category
    }
    return render(request, 'posts_by_category.html', context)





# blogs
def blogs(request, slug):
    single_post=get_object_or_404(Blogs, slug=slug, status='published')
    context = {
        'single_post':single_post
    }
    return render(request, 'blogs.html', context)



# Search
def search(request):
    keyword = request.GET.get('keyword')

    posts = Blogs.objects.none()

    if keyword:
        posts = Blogs.objects.filter(
            title__icontains=keyword
        )

    context = {
        'posts': posts,
        'keyword': keyword,
    }

    return render(request, 'search.html', context)


# Register
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    context = {
        'form': form
    }
    return render(request, 'register.html', context)