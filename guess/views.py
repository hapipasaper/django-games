import random
from django.shortcuts import render

def guess_view(request):
    # خزّني رقم عشوائي في السيشن أول مرة
    if 'target' not in request.session:
        request.session['target'] = random.randint(1, 10)

    msg = ''
    if request.method == 'POST':
        try:
            n = int(request.POST.get('number', ''))
            target = request.session['target']
            if n < target:
                msg = 'Too low 👇'
            elif n > target:
                msg = 'Too high 👆'
            else:
                msg = 'Correct! 🎉 New number generated.'
                # ابدئي جولة جديدة برقم جديد
                request.session['target'] = random.randint(1, 10)
        except ValueError:
            msg = 'Please enter a valid number.'

    return render(request, 'guess/index.html', {'message': msg})
