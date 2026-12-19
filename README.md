# Roadmap Board

A simple and interactive **Roadmap Board** built with Django. It allows users to submit ideas, explore suggestions, vote for ideas, and track their development status.

## Features

- Submit new ideas with a title and description.
- Browse all submitted ideas.
- Vote for your favorite ideas.
- View total votes for each idea.
- Filter ideas by status.
- Track idea progress:
  - Open
  - Planned
  - In Progress
  - Done
- Responsive and modern Emerald-themed user interface.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Structure

```text
django1/
│
├── ideas/
│   ├── migrations/
│   ├── static/
│   │   └── ideas/
│   │       ├── css/
│   │       │   └── app.css
│   │       └── js/
│   │           └── app.js
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── django1/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

## Future Improvements

- User authentication and profiles.
- Edit and delete submitted ideas.
- User-specific voting system.
- Search functionality.
- Admin dashboard improvements.

<<<<<<< HEAD
##Screenshots

![Roadmap Board Homepage](screenshots/homepage.png)
=======
## Screenshots

### Homepage
![Homepage](screenshots/homepage.png)

### Idea Details
![Idea Details](screenshots/idea-detail.png)

### Add New Idea
![Add Idea](screenshots/add-idea.png)

### Admin
![Admin](screenshots/admin.png)
>>>>>>> 9b034a1 (Add project screenshots to README)

## Author

**Bloody Light**

## License

This project is created for educational purposes.
