from django.http import HttpResponse
from .services import VoterService

def create_voter(request):
    VoterService.create_new_voter()
    return 'placeholder'

def get_voters(request):
    voters = VoterService.get_all_voters()
    return 'placeholder'

def get_voter_by_name(request):
    return 'placeholder'
