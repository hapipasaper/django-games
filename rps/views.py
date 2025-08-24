import random
from django.shortcuts import render

def rps_view(request):
    result = ''
    if request.method == 'POST':
        user_choice = request.POST.get('choice')
        computer_choice = random.choice(['rock', 'paper', 'scissors'])

        if user_choice == computer_choice:
            result = f"Draw! You both chose {user_choice}."
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'scissors' and computer_choice == 'paper') or \
             (user_choice == 'paper' and computer_choice == 'rock'):
            result = f"You win! {user_choice} beats {computer_choice}."
        else:
            result = f"You lose! {computer_choice} beats {user_choice}."

    return render(request, 'rps/index.html', {'result': result})