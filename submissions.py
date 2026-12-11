import csv
import datetime

ACTIVE_CSV = "active_submissions.csv"
HISTORICAL_CSV = "historical_logs.csv"

def load_submissions():
    submissions = {}
    with open(ACTIVE_CSV, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            title = row["Title"]
            submissions[title] = {
                "creator_name": row["CreatorName"],
                "genre": row["Genre"],
                "score": float(row["Score"]),
                "status": row["Status"],
                "date_received": row["DateReceived"]
            }
    return submissions

def save_submissions(submissions):
    with open(ACTIVE_CSV, mode="w", newline="") as file:
        fieldnames = ["Title", "CreatorName", "Genre", "Score", "Status", "DateReceived"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for title, details in submissions.items():
            writer.writerow({
                "Title": title,
                "CreatorName": details["creator_name"],
                "Genre": details["genre"],
                "Score": details["score"],
                "Status": details["status"],
                "DateReceived": details["date_received"]
            })

def load_logs():
    logs = []
    with open(HISTORICAL_CSV, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            logs.append({
                "log_id": row["LogID"],
                "title": row["Title"],
                "reviewer_id": row["ReviewerID"],
                "days_in_queue": int(row["DaysInQueue"]),
                "final_decision": row["FinalDecision"],
                "date_received": row["DateReceived"]
            })
    return logs

def save_logs(logs):
    with open(HISTORICAL_CSV, mode="w", newline="") as file:
        fieldnames = ["LogID", "Title", "ReviewerID", "DaysInQueue", "FinalDecision", "DateReceived"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for log in logs:
            writer.writerow({
                "LogID": log["log_id"],
                "Title": log["title"],
                "ReviewerID": log["reviewer_id"],
                "DaysInQueue": log["days_in_queue"],
                "FinalDecision": log["final_decision"],
                "DateReceived": log["date_received"]
            })

def view_submissions(submissions):
    print("\n--- CURRENT SUBMISSION QUEUE ---")
    for title, details in submissions.items():
        print("\nTitle: " + title)
        print("  Creator: " + details["creator_name"])
        print("  Genre:   " + details["genre"])
        print("  Score:   " + str(details["score"]) + "/5.0")
        print("  Status:  " + details["status"])
        print("  Date:    " + details["date_received"])
    print("--------------------------------")

def log_or_update_submission(submissions):
    print("\n--- Log or Update a Comic Submission ---")
    title = input("Enter Comic Project Title: ").strip()
    
    match_found = ""
    for existing_title in submissions:
        if existing_title.lower() == title.lower():
            match_found = existing_title

    if match_found != "":
        print("\nMatch found! Updating existing profile data for: '" + match_found + "'")
        score_input = input("Assign structural quality rating score (1.0 - 5.0): ").strip()
        
        if score_input.replace('.', '', 1).isdigit():
            new_score = float(score_input)
            if 1.0 <= new_score <= 5.0:
                submissions[match_found]["score"] = new_score
                
                print("Select Status: 1) Accepted  2) Rejected  3) Pending Review")
                status_choice = input("Enter status number choice: ").strip()
                status_map = {"1": "Accepted", "2": "Rejected", "3": "Pending Review"}
                submissions[match_found]["status"] = status_map.get(status_choice, "Pending Review")
                print("Successfully updated metadata parameters for '" + match_found + "'.")
            else:
                print("Validation Error: Score value was out of range bounds. Changes canceled.")
        else:
            print("Validation Error: System expected numeric digits.")
    else:
        print("\n'" + title + "' is a fresh concept. Initializing database submission logging...")
        creator = input("Enter Creator's Full Name: ").strip()
        genre = input("Enter Comic Genre (Action, Sci-Fi, Fantasy, Horror, Noir): ").strip()
        today_str = str(datetime.date.today())
        
        submissions[title] = {
            "creator_name": creator,
            "genre": genre,
            "score": 0.0,
            "status": "Pending Review",
            "date_received": today_str
        }
        print("Success: '" + title + "' added to the queue under 'Pending Review'.")

def record_pitch_review(submissions, logs):
    print("\n--- Review and Score Active Pitches ---")
    title = input("Enter Comic Project Title to review: ").strip()
    
    match_found = ""
    for existing_title in submissions:
        if existing_title.lower() == title.lower():
            match_found = existing_title

    if match_found == "":
        print("Validation Error: '" + title + "' does not exist in active submissions.")
        return

    reviewer_id = input("Enter Reviewer ID (e.g., REV-01): ").strip().upper()
    if reviewer_id == "":
        print("Validation Error: Reviewer ID cannot be blank.")
        return

    score_input = input("Enter Technical Score (1.0 - 5.0): ").strip()
    days_input = input("Enter Days Spent in Queue: ").strip()

    if score_input.replace('.', '', 1).isdigit() and days_input.isdigit():
        score = float(score_input)
        days_in_queue = int(days_input)
        
        if not (1.0 <= score <= 5.0):
            print("Validation Error: Score must be between 1.0 and 5.0.")
            return
        if days_in_queue < 0:
            print("Validation Error: Days in queue cannot be negative.")
            return
    else:
        print("Validation Error: Please enter valid numbers for score and days.")
        return

    print("Select Final Decision: 1) Accepted  2) Rejected")
    decision_choice = input("Enter choice (1 or 2): ").strip()
    if decision_choice == "1":
        decision = "Accepted"
    elif decision_choice == "2":
        decision = "Rejected"
    else:
        print("Validation Error: Invalid decision choice. Review canceled.")
        return

    submissions[match_found]["score"] = score
    submissions[match_found]["status"] = decision

    new_log_id = "L-" + str(1 + len(logs))
    logs.append({
        "log_id": new_log_id,
        "title": match_found,
        "reviewer_id": reviewer_id,
        "days_in_queue": days_in_queue,
        "final_decision": decision,
        "date_received": submissions[match_found]["date_received"]
    })
    print("Success! Review " + new_log_id + " recorded for '" + match_found + "'.")

def generate_correspondence(submissions):
    print("\n--- Generate Automated Correspondence ---")
    title = input("Enter Comic Project Title to generate letter for: ").strip()
    
    match_found = ""
    for existing_title in submissions:
        if existing_title.lower() == title.lower():
            match_found = existing_title

    if match_found == "":
        print("Validation Error: '" + title + "' was not found in active submissions.")
        return

    record = submissions[match_found]
    status = record["status"]
    creator = record["creator_name"]

    print("\n---------------- GENERATED LETTER ----------------")
    if status == "Accepted":
        print("Dear " + creator + ",")
        print("\nCongratulations! We are thrilled to inform you that your comic pitch,")
        print("'" + match_found + "', has been ACCEPTED for publication by KAN Comics.")
        print("Our editorial team will follow up soon with contract details.")
        print("\nBest regards,\nKAN Editorial Board")
    elif status == "Rejected":
        print("Dear " + creator + ",")
        print("\nThank you for submitting your pitch '" + match_found + "' to KAN Comics.")
        print("While we appreciated reviewing your concept, we have decided not to move")
        print("forward with it at this time. We wish you the best of luck.")
        print("\nSincerely,\nKAN Editorial Board")
    else:
        print("The submission '" + match_found + "' is currently '" + status + "'.")
        print("A correspondence letter can only be generated for Accepted or Rejected pitches.")
    print("--------------------------------------------------")