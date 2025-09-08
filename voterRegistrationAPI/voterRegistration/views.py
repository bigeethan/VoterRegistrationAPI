from django.http import HttpResponse, HttpRequest, JsonResponse
from voterRegistrationAPI.voterRegistration.services import create_new_voter
from voterRegistrationAPI.voterRegistration.models import Voter


def create_voter(request: HttpRequest, *, first_name, last_name, dob, address, town, state, political_party) -> HttpResponse:
    if request.method == "POST":
        voter = create_new_voter(
            first_name=first_name,
            last_name=last_name,
            dob=dob,
            address=address,
            town=town,
            state=state,
            political_party=political_party,
        )
        return HttpResponse(voter)
    else:
        return HttpResponse("Wrong HTTP request, only POST requests are allowed")


def get_voters(request: HttpRequest) -> HttpResponse:
    if request.method == "GET":
        voters = Voter.objects.all()
        voter_list = list(
            voters.values("first_name", "last_name", "dob", "address", "town", "state", "political_party"))
        return JsonResponse({
            "result": "success",
            "voters": voter_list,
        })
    else:
        return HttpResponse("Wrong HTTP request, only GET requests are allowed")


def get_voter_by_name(request: HttpRequest, first_name, last_name, dob) -> HttpResponse:
    if request.method == "GET":
        voters = Voter.objects.filter(first_name=first_name, last_name=last_name, dob=dob)
        voter_list = list(
            voters.values("first_name", "last_name", "dob", "address", "town", "state", "political_party"))
        return JsonResponse({
            "result": "success",
            "voters": voter_list,
        })
    else:
        return HttpResponse("Wrong HTTP request, only GET requests are allowed")
