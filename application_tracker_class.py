from application_class import Application

class ApplicationTracker:
    def __init__(self):
        self.applications = []
        self.current_id = 0

    def get_new_id (self):
        self.current_id += 1
        return self.current_id

    def add_application (self, my_application):
        application_id = self.get_new_id()
        my_application.id = application_id
        self.applications.append(my_application)
        return True

    def search_applications (self, company_name):
        search_results = []
        for application in self.applications:
            if company_name.lower() in application.company.lower():
                search_results.append(application)
        return search_results

    def display_applications (self, my_list = None):
        if my_list is None:
            my_list = self.applications
        print('\nDisplaying applications:')
        print('\n========================================\n')
        for application in my_list:
            print(f"Application_id : {application.id}")
            for key, value in vars(application).items():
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
                elif key == 'id':
                    continue
                else:
                    print(f"{key.title()} : {value}")
            print('\n========================================\n')

    def update_applications (self, application_id, my_list):
        for application in self.applications:
            if application.id == int(application_id):
                for item in my_list:
                    if len(item) != 2:
                        raise ValueError("Each update must contain a field and a value.")
                    if item[1].strip() == '':
                        raise ValueError("The field value cannot be blank.")
                    if item[0] not in Application.application_fields:
                        raise ValueError("Invalid field attribute for the application.")

                for item in my_list:
                    if item[0] == 'required_skills':
                        splitted_items = []
                        splitted_items_unstripped = item[1].split(',')
                        for splitted_item in splitted_items_unstripped:
                            splitted_items.append(splitted_item.strip())
                        setattr(application, item[0], splitted_items)
                    elif item[0] in Application.application_fields:
                        setattr(application, item[0], item[1])
                return True
        raise ValueError(f"No application found with ID {application_id}.")

    def delete_applications (self, application_id):
        for application in self.applications:
            if application.id == application_id:
                self.applications.remove(application)
                return True
        raise LookupError(f"No application found with ID {application_id}.")

    def filter_applications (self, status):
        filter_list = []
        for application in self.applications:
            if application.status.lower() == status.lower():
                filter_list.append(application)
        return filter_list
