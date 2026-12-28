# Internship Application Tracker

A command-line application built with Python to manage and track internship applications.

## Features

- Add new internship applications.
- Automatically generate unique application IDs.
- Display all saved applications.
- Search applications by company name.
- Filter applications by status.
- Update existing application records.
- Delete applications.
- Validate required and unexpected fields.
- Interactive command-line interface.

## Technologies Used

- Python
- Python standard library (`ast`)

## Getting Started

### Requirements
- Python 3

### Installation

Clone the repository:

```bash
git clone https://github.com/samarpanrana95/internship-application-tracker.git
cd internship-application-tracker
```

### Run the application

```bash
python main.py
```

## Available Commands

| Command | Description |
|---|---|
| `add` | Add an application |
| `display` | Display all applications |
| `search` | Search by company |
| `filter` | Filter by application status |
| `update` | Update an application |
| `delete` | Delete an application |
| `help` | Display instructions |
| `quit` | Exit the application |

## Application Statuses

- Interested
- Applied
- Assessment
- Interview
- Offer
- Rejected
- Withdrawn

## Current Limitations

Application data is stored in memory. All records are lost when the program exits.

Persistent storage and database integration are not implemented in this version.

## Future Improvements

- Persistent data storage.
- Stronger input and field validation.
- Improved command-line interface.

## Author

Samarpan Rana