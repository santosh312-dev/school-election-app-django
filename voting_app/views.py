from django.shortcuts import render, redirect
from .models import Candidate, CandidateVote
from collections import defaultdict
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth import authenticate, login

def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirect to homepage or another page
        else:
            # Handle invalid login
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    else:
        return render(request, 'registration/login.html')


@login_required
def election_result(request):
    candidates = CandidateVote.objects.all().order_by('-category', '-vote_count')
    categories = defaultdict(list)

    # Group by category and compute percentage
    for candidate in candidates:
        categories[candidate.category].append(candidate)

    results = {}
    for category, candidate_list in categories.items():
        max_votes = max(c.vote_count for c in candidate_list) or 1  # avoid division by zero
        enriched_candidates = []
        for c in candidate_list:
            percentage = round((c.vote_count / max_votes) * 100)
            enriched_candidates.append({
                'name': c.candidate_name,
                'votes': c.vote_count,
                'percentage': percentage,
                'bar_width': f"{percentage}%",
            })
        results[category] = enriched_candidates

    return render(request, 'voting_app/result.html', {'results': results})


def middle_home(request):
    return render(request,'voting_app/middle_home.html')

def blue_house_middle_block_vote(request):
    candidates = Candidate.objects.all()
    blue_house_middle_captains = candidates.filter(category='Blue House Middle Captain')
    blue_house_captains = candidates.filter(category='Blue House Captain')
    blue_house_vice_captains = candidates.filter(category='Blue House Vice Captain')
    context={
        'blue_house_middle_captains':blue_house_middle_captains,
        'blue_house_captains':blue_house_captains,
        'blue_house_vice_captains':blue_house_vice_captains
        }
    return render(request,'voting_app/blue_house_vote_middle.html',context)


def green_house_middle_block_vote(request):
    candidates = Candidate.objects.all()
    green_house_middle_captains = candidates.filter(category='Green House Middle Captain')
    green_house_captains = candidates.filter(category='Green House Captain')
    green_house_vice_captains = candidates.filter(category='Green House Vice Captain')
    context={
        'green_house_middle_captains':green_house_middle_captains,
        'green_house_captains':green_house_captains,
        'green_house_vice_captains':green_house_vice_captains
        }
    return render(request,'voting_app/green_house_vote_middle.html',context)

def red_house_middle_block_vote(request):
    candidates = Candidate.objects.all()
    red_house_middle_captains = candidates.filter(category='Red House Middle Captain')
    red_house_captains = candidates.filter(category='Red House Captain')
    red_house_vice_captains = candidates.filter(category='Red House Vice Captain')
    context={
        'red_house_middle_captains':red_house_middle_captains,
        'red_house_captains':red_house_captains,
        'red_house_vice_captains':red_house_vice_captains
        }
    return render(request,'voting_app/red_house_vote_middle.html',context)


def yellow_house_middle_block_vote(request):
    candidates = Candidate.objects.all()
    yellow_house_middle_captains = candidates.filter(category='Yellow House Middle Captain')
    yellow_house_captains = candidates.filter(category='Yellow House Captain')
    yellow_house_vice_captains = candidates.filter(category='Yellow House Vice Captain')
    context={
        'yellow_house_middle_captains':yellow_house_middle_captains,
        'yellow_house_captains':yellow_house_captains,
        'yellow_house_vice_captains':yellow_house_vice_captains
        }
    return render(request,'voting_app/yellow_house_vote_middle.html',context)

def home(request):
    return render(request, 'voting_app/home.html')

def prefects_vote(request):
    candidates = Candidate.objects.all()
    prefect_boy_candidates = candidates.filter(category='Prefect Boy')
    prefect_girl_candidates = candidates.filter(category='Prefect Girl')
    vice_prefect_boy_candidates = candidates.filter(category='Vice Prefect Boy')
    vice_prefect_girl_candidates = candidates.filter(category='Vice Prefect Girl')
    
     # Initialize default values for the names and categories
    prefect_boy_name = None
    prefect_girl_name = None
    vice_prefect_boy_name = None
    vice_prefect_girl_name = None
    prefect_boy_category = None
    prefect_girl_category = None
    vice_prefect_boy_category = None
    vice_prefect_girl_category = None

    if request.method == "POST":
        prefect_boy_name = request.POST.get('prefect_boy')
        prefect_girl_name = request.POST.get('prefect_girl')
        vice_prefect_boy_name = request.POST.get('vice_prefect_boy')
        vice_prefect_girl_name = request.POST.get('vice_prefect_girl')

        # Optional: also get the categories (if needed)
        prefect_boy_category = request.POST.get('prefect_boy_category')
        prefect_girl_category = request.POST.get('prefect_girl_category')
        vice_prefect_boy_category = request.POST.get('vice_prefect_boy_category')
        vice_prefect_girl_category = request.POST.get('vice_prefect_girl_category')
        # print("Prefect Boy:", prefect_boy_name, "| Category:", prefect_boy_category)
        # print("Prefect Girl:", prefect_girl_name, "| Category:", prefect_girl_category)
        # print("Vice Prefect Boy:", vice_prefect_boy_name, "| Category:", vice_prefect_boy_category)
        # print("Vice Prefect Girl:", vice_prefect_girl_name, "| Category:", vice_prefect_girl_category)
        # Step 3: Save Prefect Boy Vote
        if prefect_boy_name and prefect_boy_category:
            prefect_boy_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=prefect_boy_name,
                category=prefect_boy_category
            )
            if not created:
                prefect_boy_vote.vote_count += 1  # Existing record -> increase vote count
            else:
                prefect_boy_vote.vote_count = 1  # New record -> set first vote
            prefect_boy_vote.save()

        # Step 4: Save Prefect Girl Vote
        if prefect_girl_name and prefect_girl_category:
            prefect_girl_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=prefect_girl_name,
                category=prefect_girl_category
            )
            if not created:
                prefect_girl_vote.vote_count += 1
            else:
                prefect_girl_vote.vote_count = 1
            prefect_girl_vote.save()

        # Step 5: Save Vice Prefect Boy Vote
        if vice_prefect_boy_name and vice_prefect_boy_category:
            vice_prefect_boy_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=vice_prefect_boy_name,
                category=vice_prefect_boy_category
            )
            if not created:
                vice_prefect_boy_vote.vote_count += 1
            else:
                vice_prefect_boy_vote.vote_count = 1
            vice_prefect_boy_vote.save()

        # Step 6: Save Vice Prefect Girl Vote
        if vice_prefect_girl_name and vice_prefect_girl_category:
            vice_prefect_girl_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=vice_prefect_girl_name,
                category=vice_prefect_girl_category
            )
            if not created:
                vice_prefect_girl_vote.vote_count += 1
            else:
                vice_prefect_girl_vote.vote_count = 1
            vice_prefect_girl_vote.save()
            
        else:
            prefect_girl_name = None
            prefect_girl_category = None
            prefect_boy_name = None
            prefect_boy_category = None
            vice_prefect_girl_name = None
            vice_prefect_girl_category = None
            vice_prefect_boy_name = None
            vice_prefect_boy_category = None

    context = {
        'prefect_boy_candidates': prefect_boy_candidates,
        'prefect_girl_candidates': prefect_girl_candidates,
        'vice_prefect_boy_candidates': vice_prefect_boy_candidates,
        'vice_prefect_girl_candidates': vice_prefect_girl_candidates,

            # Sending the selected names and categories to the template
        'prefect_girl_name': prefect_girl_name,
        'prefect_girl_category': prefect_girl_category,
        'prefect_boy_name': prefect_boy_name,
        'prefect_boy_category': prefect_boy_category,
        'vice_prefect_girl_name': vice_prefect_girl_name,
        'vice_prefect_girl_category': vice_prefect_girl_category,
        'vice_prefect_boy_name': vice_prefect_boy_name,
        'vice_prefect_boy_category': vice_prefect_boy_category,
    }

    return render(request, 'voting_app/prefects_vote.html', context)

def red_house_vote(request):
    candidates = Candidate.objects.all()
    red_house_captains = candidates.filter(category='Red House Captain')
    red_house_vice_captains = candidates.filter(category='Red House Vice Captain')
    return render(request, 'voting_app/red_house_vote.html',{'red_house_captains':red_house_captains,'red_house_vice_captains':red_house_vice_captains})

def green_house_vote(request):
    candidates = Candidate.objects.all()
    green_house_captains = candidates.filter(category='Green House Captain')
    green_house_vice_captains = candidates.filter(category='Green House Vice Captain')
    return render(request, 'voting_app/green_house_vote.html',{'green_house_captains':green_house_captains,'green_house_vice_captains':green_house_vice_captains})

def blue_house_vote(request):
    candidates = Candidate.objects.all()
    blue_house_captains = candidates.filter(category='Blue House Captain')
    blue_house_vice_captains = candidates.filter(category='Blue House Vice Captain')
    return render(request, 'voting_app/blue_house_vote.html',{'blue_house_captains':blue_house_captains,'blue_house_vice_captains':blue_house_vice_captains})

def yellow_house_vote(request):
   
    candidates = Candidate.objects.all()
    yellow_house_captains = candidates.filter(category='Yellow House Captain')
    yellow_house_vice_captains = candidates.filter(category='Yellow House Vice Captain')
    return render(request, 'voting_app/yellow_house_vote.html',{'yellow_house_captains':yellow_house_captains,'yellow_house_vice_captains':yellow_house_vice_captains})

def middle_block_vote(request):
    candidates = Candidate.objects.all()
    middle_block_captains = candidates.filter(category='Middle Block Captain')
    return render(request, 'voting_app/middle_block_vote.html',{'middle_block_captains':middle_block_captains})



def middle_block(request):
    return render(request, 'voting_app/middle_block.html')


from django.shortcuts import redirect
from .models import CandidateVote  # Import the model for voting (assuming you have this model)

def cast_vote(request):
    # Step 1: Handle the form submission (POST request)
    if request.method == "POST":
        # Step 2: Retrieve the candidate names and categories from the form data
        captain_name = request.POST.get('c_name')  # Candidate name for captain
        captain_category = request.POST.get('c_category')  # Category for captain
        vice_captain_name = request.POST.get('vc_name')  # Candidate name for vice-captain
        vice_captain_category = request.POST.get('vc_category')  # Category for vice-captain
        mbc_name=request.POST.get('mbc_name')
        mbc_category=request.POST.get('mbc_category')
        # print("captain",captain_name,"category",captain_category,"vice ",vice_captain_name,"category",vice_captain_category)

        # Step 3: Check and update or create a vote entry for the captain
        if captain_name and captain_category:
            # Check if the combination of name and category already exists
            captain_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=captain_name,
                category=captain_category
            )
            if not created:
                captain_vote.vote_count += 1  # Increment vote count if record exists
            else:
                captain_vote.vote_count = 1  # Set vote count to 1 if new record is created
            captain_vote.save()  # Save the vote count (new or updated)

        # Step 4: Check and update or create a vote entry for the vice-captain
        if vice_captain_name and vice_captain_category:
            # Check if the combination of name and category already exists
            vice_captain_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=vice_captain_name,
                category=vice_captain_category
            )
            if not created:
                vice_captain_vote.vote_count += 1  # Increment vote count if record exists
            else:
                vice_captain_vote.vote_count = 1  # Set vote count to 1 if new record is created
            vice_captain_vote.save()  # Save the vote count (new or updated)

        if mbc_name and mbc_category:
            # Check if the combination of name and category already exists
            captain_vote, created = CandidateVote.objects.get_or_create(
                candidate_name=mbc_name,
                category=mbc_category
            )
            if not created:
                captain_vote.vote_count += 1  # Increment vote count if record exists
            else:
                captain_vote.vote_count = 1  # Set vote count to 1 if new record is created
            captain_vote.save()  # Save the vote count (new or updated)

        # Step 5: Redirect back to the page from where the request was triggered
        referer = request.META.get('HTTP_REFERER')
        
        # Redirect back to the referring page
        return redirect(referer)
