import submissions
import reports
import simulation

def show_menu():
    print("\n=============================================")
    print("     KAN COMICS: SLUSH PILE MANAGER MENU     ")
    print("=============================================")
    print("1. Log or Update a Comic Submission")
    print("2. View All Active Pitches")
    print("3. Review and Score Active Pitches (Record Review)")
    print("4. View Editorial Review Summary Report")
    print("5. Generate Historical Analytical Charts")
    print("6. Run Predictive Quarter Simulation")
    print("7. Generate Automated Correspondence")
    print("8. Save and Exit")
    print("=============================================")

def main():
    submission_database = submissions.load_submissions()
    historical_logs = submissions.load_logs()
    
    while True:
        show_menu()
        choice = input("Select an option (1-8): ").strip()
        
        if choice == '1':
            submissions.log_or_update_submission(submission_database)
        elif choice == '2':
            submissions.view_submissions(submission_database)
        elif choice == '3':
            submissions.record_pitch_review(submission_database, historical_logs)
        elif choice == '4':
            reports.show_report(submission_database, historical_logs)
        elif choice == '5':
            reports.generate_charts(submission_database, historical_logs)
        elif choice == '6':
            simulation.run_simulation()
        elif choice == '7':
            submissions.generate_correspondence(submission_database)
        elif choice == '8':
            submissions.save_submissions(submission_database)
            submissions.save_logs(historical_logs)
            print("\nAll CSV databases saved successfully. Goodbye.")
            break
        else:
            print("\nInvalid choice! Please select a valid number from the menu (1-8).")

main()