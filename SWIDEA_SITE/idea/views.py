from django.shortcuts import render, get_object_or_404, redirect
from .models import Idea, IdeaStar
from devtool.models import Devtool
from django.http import JsonResponse
from django.db.models import Count
from django.contrib.auth.decorators import login_required

def idea_list(request):
    ideas = Idea.objects.all()
    sort = request.GET.get('sort', 'title')

    if sort == 'oldest':
        ideas = ideas.order_by('created_at')
    elif sort =='star':
        ideas = ideas.annotate(star_count=Count('ideastar')).order_by('-star_count')
    elif sort == 'latest':
        ideas = ideas.order_by('-created_at')
    elif sort == 'interest':
        ideas = ideas.order_by('-interest')
    else:
        ideas = ideas.order_by('title')


    starred_ids = []

    if request.user.is_authenticated:
        starred_ids = IdeaStar.objects.filter(
        user=request.user
        ).values_list('idea_id', flat=True)

    context = {
        'ideas': ideas,
        'sort': sort,
        'starred_ids': starred_ids,
    }

    return render(request, 'idea/idea_list.html', context)

def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    starred = False

    if request.user.is_authenticated:
        starred = IdeaStar.objects.filter(
            user=request.user,
            idea=idea
        ).exists()

    context = {
        'idea': idea,
        'starred': starred,
    }

    return render(request, 'idea/idea_detail.html', context)

@login_required
def idea_create(request):
    devtools = Devtool.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        interest = request.POST.get('interest')
        devtool_id = request.POST.get('devtool')
        idea = Idea.objects.create(title=title,image = image, content=content,interest = interest,devtool_id=devtool_id)
        return redirect('idea-detail', pk=idea.pk)
    return render(request, 'idea/idea_form.html',{'devtools': devtools})

@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    devtools = Devtool.objects.all()
    if request.method == 'POST':
        idea.title = request.POST.get('title')
        idea.content = request.POST.get('content')
        if request.FILES.get('image'):
            idea.image = request.FILES.get('image')

        idea.interest = request.POST.get('interest')
        idea.devtool_id = request.POST.get('devtool')

        idea.save()
        return redirect('idea-detail', pk=pk)
    return render(request, 'idea/idea_form.html', {'idea': idea,'devtools': devtools})

@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('idea-list')
    return render(request, 'idea/idea_delete.html', {'idea': idea})

def idea_star(request,pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'login_required'}, status=401)

        star = IdeaStar.objects.filter(user=request.user, idea=idea)

        if star.exists():
            star.delete()
            return JsonResponse({'starred': False})
        else:
            IdeaStar.objects.create(user=request.user, idea=idea)
            return JsonResponse({'starred': True})

    return JsonResponse({'error': 'POST required'}, status=405)

def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'login_required'}, status=401)

        action = request.POST.get('action')

        if action == 'plus':
            idea.interest += 1
        elif action == 'minus':
            idea.interest -= 1
        else:
            return JsonResponse({'error': 'invalid_action'}, status=400)

        idea.save()
        return JsonResponse({'interest': idea.interest})

    return JsonResponse({'error': 'POST required'}, status=405)


