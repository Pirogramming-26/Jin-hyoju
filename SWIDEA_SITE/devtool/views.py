from django.shortcuts import render, get_object_or_404, redirect
from .models import Devtool
from idea.models import Idea
from django.contrib.auth.decorators import login_required


def devtool_list(request):
    devtools = Devtool.objects.all()
    return render(request, 'devtool/devtool_list.html', {'devtools': devtools})


def devtool_detail(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)
    ideas = Idea.objects.filter(devtool=devtool)

    context = {
        'devtool': devtool,
        'ideas': ideas,
    }

    return render(request, 'devtool/devtool_detail.html', context)

@login_required
def devtool_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        kind = request.POST.get('kind')
        content = request.POST.get('content')

        devtool = Devtool.objects.create(
            name=name, kind=kind, content=content
        )

        return redirect('devtool-detail', pk=devtool.pk)

    return render(request, 'devtool/devtool_form.html')

@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)

    if request.method == 'POST':
        devtool.name = request.POST.get('name')
        devtool.kind = request.POST.get('kind')
        devtool.content = request.POST.get('content')

        devtool.save()

        return redirect('devtool-detail', pk=pk)

    return render(request, 'devtool/devtool_form.html', {'devtool': devtool})

@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)

    if request.method == 'POST':
        devtool.delete()
        return redirect('devtool-list')

    return render(request, 'devtool/devtool_delete.html', {'devtool': devtool})
    