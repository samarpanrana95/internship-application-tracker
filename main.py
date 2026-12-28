import help
import ast

applications = []

application_fields = ['company', 'position', 'job_link', 'date_applied', 'required_skills', 'status', 'notes']
current_id = 0

def get_new_id ():
    global current_id
    current_id += 1
    return current_id

def add_application (applications, application):
    # Check if extra fields are given 
    for key in application.keys():
        if key not in application_fields:
            print(f"You are trying to insert a field that is not in the correct format. '{key}' should not be inputted.")
            print("Failed.")
            return False

    # Check if the necessary fields are given
    for application_field in application_fields:
        if application_field not in application.keys():
            print(f"You are missing the {application_field} field in application.")
            print("Failed.")
            return False
    
    application_id = get_new_id()
    application['id'] = application_id
    applications.append(application)
    print("Success.")
    return True

def search_applications (applications, company_name):
    search_results = []
    for application in applications:
        if company_name.lower() in application['company'].lower():
            search_results.append(application)
    return search_results

def display_applications (applications):
    print('\nDisplaying all the applications:')
    print('\n========================================\n')
    for application in applications:
        for key, value in application.items():
            if type(value) == list:
                my_list_format_string = (f"{key.title()} : ")
                my_list_format_string += '['
                for i in range(len(value)):
                    if i == (len(value) - 1):
                        my_list_format_string += f"{value[i]}"
                        continue
                    my_list_format_string += f"{value[i]}, "
                my_list_format_string += ']'
                print(my_list_format_string)      
            else: 
                print(f"{key.title()} : {value}")   
        print('\n========================================\n')

def update_applications (applications, application_id, my_dict):
    if not my_dict:
        print('The input updates cannot be emtpy.')
        print('Failed.\n')
        return False
    for application in applications:
        if application['id'] == application_id:
            for key in my_dict.keys():
                if key not in application_fields:
                    print(f"You are trying to insert a field that is not in the correct format. '{key}' should not be inputted.")
                    print("Failed.")
                    return False
            for key,value in my_dict.items():
                application[key] = value
            print('Success.\n')
            return True
    print("Didn't find the application with the id.")
    print('Failed.\n')
    return False

def delete_applications (applications, application_id):
    for application in applications:
        if application['id'] == application_id:
            applications.remove(application)
            print('Success.\n')
            return True
    print('Failed.\n')
    return False

def filter_applications (applications, status):
    filter_list = []
    for application in applications:
        if application['status'].lower() == status.lower():
            filter_list.append(application)
    return filter_list

while True:
    user_operation = input("Application is listening: ")

    # Display help if the input is help or similar to it
    if user_operation == "\\help" or user_operation == 'help' or user_operation == 'helpp' or user_operation == 'hhelp' or user_operation == 'hellp':
        help.print_help()

    if user_operation == 'add':
        user_input = input("""Input an application in the format: \n
        {
            'company' : 'Company_name',
            'position' : 'Position_level',
            'job_link' : 'Job_url_link',
            'date_applied' : 'YYYY-MM-DD',
            'required_skills' : ['Skill1', 'Skill2'],
            'status' : 'Status',
            'notes' : 'Notes',
        }\n\n Your application: """)
        add_application(applications, ast.literal_eval(user_input))
        print('\n')
    elif user_operation == 'display':
        display_applications(applications)
        print('\n')
    elif user_operation == 'search':
        user_input = input('Input the company name to search for: ')
        search_results = search_applications(applications, user_input)
        if search_results:
            display_applications(search_results)
        else:
            print("No searches found.")
        print('\n')
    elif user_operation == 'update':
        user_application_id = int(input("Input the application_id, then the updates you want to implement in a dictionary: \nFor example,\n2, {'status' : 'Rejected'}\n Your application_id: "))
        user_application_update = input("Your application update: ")
        user_application_update = ast.literal_eval(user_application_update)
        update_applications(applications, user_application_id, user_application_update)
    elif user_operation == 'delete':
        user_input = int(input("Input the application_id of the application you want to delete: "))
        delete_applications(applications, user_input)
    elif user_operation == 'filter':
        user_input = input('Input the status to filter for: ')
        filter_results = filter_applications(applications, user_input)
        if filter_results:
            display_applications(filter_results)
        else:
            print("No filter searches found.")
        print('\n')
    elif user_operation == 'quit' or user_operation == 'exit':
        print('\n')
        break