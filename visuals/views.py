from django.shortcuts import render


def target_practice(request):
    """Render the interactive 3D Hydra Target for cracking practice"""
    return render(request, 'visuals/target.html')
