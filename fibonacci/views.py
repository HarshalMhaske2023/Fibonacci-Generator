from django.shortcuts import render
from django.http import JsonResponse

def fibonacci_sequence(n):
    """Generate Fibonacci sequence up to n terms."""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

def fibonacci_view(request):
    """Handle the Fibonacci number generation request."""
    if request.method == 'POST':
        try:
            n = int(request.POST.get('terms', 10))
            if n < 1 or n > 100:  # Limit to reasonable values
                n = 10
        except (ValueError, TypeError):
            n = 10
        
        sequence = fibonacci_sequence(n)
        return render(request, 'fibonacci/index.html', {
            'sequence': sequence,
            'terms': n,
            'show_result': True
        })
    
    return render(request, 'fibonacci/index.html', {'show_result': False})

def fibonacci_api(request, terms):
    """API endpoint to get Fibonacci sequence as JSON."""
    try:
        n = int(terms)
        if n < 1 or n > 100:  # Limit to reasonable values
            return JsonResponse({'error': 'Please provide a number between 1 and 100'}, status=400)
    except (ValueError, TypeError):
        return JsonResponse({'error': 'Invalid input. Please provide a number.'}, status=400)
    
    sequence = fibonacci_sequence(n)
    return JsonResponse({'sequence': sequence})
