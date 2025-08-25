from voterRegistrationAPI.voterRegistration.models import Voter

class VoterService:
    @staticmethod
    def get_all_voters():
        return Voter.objects.all()

    @staticmethod
    def create_new_voter(first_name, last_name, dob, address, town, state, political_party):
        return Voter.objects.create(first_name=first_name, last_name=last_name, dob=dob, address=address, town=town, state=state, political_party=political_party)
