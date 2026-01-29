from django.shortcuts import render, redirect
from .forms import CreateAirportForm, SearchAirportForm
from .models import Airport

# Add airport route
def add_airport(request):
    if request.method == 'POST':
        form = CreateAirportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_airport')
    else:
        form = CreateAirportForm()
    return render(request, 'routes/add_airport.html', {'form': form})


# Question 1: Last reachable node
def search_last_node(request):
    result = None

    if request.method == 'POST':
        form = SearchAirportForm(request.POST)
        if form.is_valid():
            current = form.cleaned_data['airport']
            direction = form.cleaned_data['direction']

            if direction == 'left':
                while current.left_node:
                    current = current.left_node
            else:
                while current.right_node:
                    current = current.right_node

            result = current
    else:
        form = SearchAirportForm()

    return render(request, 'routes/search_last_node.html', {
        'form': form,
        'result': result
    })


# Question 2 & 3
def stats_view(request):
    longest = Airport.objects.order_by('-duration').first()
    shortest = Airport.objects.order_by('duration').first()

    return render(request, 'routes/stats.html', {
        'longest': longest,
        'shortest': shortest
    })
