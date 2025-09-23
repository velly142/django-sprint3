from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from .models import Post, Category


ORDER_BY_LATEST = '-pub_date'


def object_filters():
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    )


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True)
    post_list = category.posts.filter(
        is_published=True,
        pub_date__lte=timezone.now()
    ).order_by(ORDER_BY_LATEST)
    context = {'category': category, 'post_list': post_list}

    return render(request, 'blog/category.html', context)


def post_detail(request, id):
    post = get_object_or_404(object_filters(), pk=id)
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def index(request):
    post_list = object_filters().select_related(
        'location',
        'author'
    ).order_by(ORDER_BY_LATEST)[:5]
    context = {'post_list': post_list}
    return render(request, 'blog/index.html', context)
