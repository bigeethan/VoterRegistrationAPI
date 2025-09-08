from voterRegistrationAPI.voterRegistration.models import Voter

def create_new_voter(first_name, last_name, dob, address, town, state, political_party) -> Voter:
    voter = Voter(
        first_name = first_name,
        last_name = last_name,
        dob = dob,
        address = address,
        town = town,
        state = state,
        political_party = political_party,
    )
    voter.save()
    return voter
