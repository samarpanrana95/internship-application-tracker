
import help
import ast
from application_tracker_class import ApplicationTracker
from application_class import Application

print('\nHello and welcome to Application Tracker.')
print('\n========================================\n')
application_tracker = ApplicationTracker()
while True:
    user_operation = input("Application Tracker is listening: ")

    # Display help if the input is help or similar to it
    if user_operation == "\\help" or user_operation == 'help' or user_operation == 'helpp' or user_operation == 'hhelp' or user_operation == 'hellp':
        help.print_help()

    if user_operation == 'add':
        company_name = input("What is the company name? ")
        position = input("What is the position level? ")
        job_link = input("What is the job url link? ")
        date_applied = input("What is the date applied (YYYY-MM-DD)? ")
        
        # Extract the string items from required skills into a list
        required_skills_string = input("What are the required skills? (List them separated by commas) ")
        required_skills_unstripped = required_skills_string.split(',')
        required_skills = []
        for required_skill in required_skills_unstripped:
            required_skill = required_skill.strip()
            required_skills.append(required_skill)

        status = input("What is the status? ")
        notes = input("Any notes? ")

        try: 
            my_application = Application(company_name, position, job_link, date_applied, required_skills, status, notes)
            application_tracker.add_application(my_application)
            print('\nSuccessfully added the application.')
            print('\n========================================\n')
        except ValueError as e:
            print(f'\n{e} Try again.')
            print('\n========================================\n')

    elif user_operation == 'display':
        application_tracker.display_applications()

    elif user_operation == 'search':
        user_input = input('Input the company name to search for: ')
        search_results = application_tracker.search_applications(user_input)
        if search_results:
            application_tracker.display_applications(search_results)
        else:
            print("No searches found.")
        print('\n')

    elif user_operation == 'update':
        user_application_id = input("What application_id do you want to update? ")
        user_update_list = []
        while True:
            my_string = input("Input the field you want and the value you want to be updated separated by commas (example=> status, applied), type 'quit' to stop: ")
            if my_string == 'quit':
                break
            list_splitted_stripped = []
            if my_string.lower().startswith('required_skills'):
                list_splitted_stripped = my_string.split(',', maxsplit=1)
            else:
                list_splitted_unstripped = my_string.split(',')
                for item in list_splitted_unstripped:
                    item = item.strip()
                    list_splitted_stripped.append(item)
            user_update_list.append(list_splitted_stripped)
        try: 
            application_tracker.update_applications(user_application_id, user_update_list)
            print('\nSuccessfully updated the application.')
            print('\n========================================\n')
        except ValueError as e:
            print(f'{e}\n')

    elif user_operation == 'delete':
        user_input = input("Input the application_id of the application you want to delete: ")
        try: 
            user_input = int(user_input)
            application_tracker.delete_applications(user_input)
            print('\nSuccessfully deleted the application.')
            print('\n========================================\n')
        except ValueError:
            print('You need to input a digit for application_id.')
        except LookupError as e:
            print(f'{e}')

    elif user_operation == 'filter':
        user_input = input('Input the status to filter for: ')
        filter_results = application_tracker.filter_applications(user_input)
        if filter_results:
            application_tracker.display_applications(filter_results)
        else:
            print("No filter searches found.")
        print('\n')
        
    elif user_operation == 'quit' or user_operation == 'exit':
        print('\n')
        break
