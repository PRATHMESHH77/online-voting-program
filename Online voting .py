voted_ids = set()
votes = {}

candidates = {
    1: "Candidate A",
    2: "Candidate B",
    3: "Candidate C"
}

def valid_voter_id(voter_id):
    return (
        len(voter_id) == 10 and
        voter_id[:3].isalpha() and
        voter_id[:3].isupper() and
        voter_id[3:].isdigit()
    )

def show_candidates():
    for cid, name in candidates.items():
        print(cid, "-", name)

def vote():
    voter_id = input("Enter Voter ID (ABC1234567): ")

    if not valid_voter_id(voter_id):
        print("Invalid Voter ID format\n")
        return

    if voter_id in voted_ids:
        print("This Voter ID has already voted\n")
        return

    show_candidates()
    cid = input("Enter Candidate ID: ")

    if not cid.isdigit() or int(cid) not in candidates:
        print("Invalid Candidate ID\n")
        return

    voted_ids.add(voter_id)
    votes[voter_id] = int(cid)
    print("Vote cast successfully\n")

def show_results():
    result = {cid: 0 for cid in candidates}

    for cid in votes.values():
        result[cid] += 1

    for cid, count in result.items():
        print(candidates[cid], ":", count)

while True:
    print("1. Vote")
    print("2. View Results")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        vote()
    elif choice == '2':
        show_results()
    elif choice == '3':
        break
    else:
        print("Invalid choice\n")
