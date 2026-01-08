"""
Views for the News application.

This module contains view logic for handling HTTP requests related to
news articles. These views provide basic functionality to list articles,
view a single article, and create a new article.
"""

from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .models import Article, Publisher


def article_list(request):
    """
    Display a list of approved articles.

    Returns:
        HttpResponse: Rendered page showing approved articles ordered by newest first.
    """
    articles = (
        Article.objects.select_related("publisher", "journalist")
        .filter(approved=True)
        .order_by("-created_at")
    )
    return render(request, "news/article_list.html", {"articles": articles})


def article_detail(request, article_id: int):
    """
    Display a single approved article.

    Args:
        article_id (int): The ID of the article to display.

    Returns:
        HttpResponse: Rendered page showing the article details.
    """
    article = get_object_or_404(Article, id=article_id, approved=True)
    return render(request, "news/article_detail.html", {"article": article})


@require_http_methods(["GET", "POST"])
def article_create(request):
    """
    Create a new article.

    This is a simple form-handling view (no authentication required in this basic version).
    If a publisher is provided, it will be linked to the new article.

    Returns:
        HttpResponse: Form page on GET, or redirect to article list on successful POST.
    """
    if request.method == "POST":
        title = (request.POST.get("title") or "").strip()
        content = (request.POST.get("content") or "").strip()
        publisher_name = (request.POST.get("publisher") or "").strip()

        if not title or not content:
            return render(
                request,
                "news/article_form.html",
                {"error": "Title and content are required."},
            )

        publisher = None
        if publisher_name:
            publisher, _ = Publisher.objects.get_or_create(name=publisher_name)

        Article.objects.create(
            title=title,
            content=content,
            publisher=publisher,
            approved=False,  # default workflow: needs approval
        )
        return redirect("article_list")

    return render(request, "news/article_form.html")
