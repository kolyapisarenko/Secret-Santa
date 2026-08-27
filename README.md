# 🎅 Secret Santa

A simple web application for organizing Secret Santa events.

The application allows you to add participants manually, generate them with Faker, or upload a CSV file. After configuring the event, the application generates Secret Santa assignments and can send the results directly to participants via email.

🔗 **Live Demo:** [Secret Santa](https://secret-santa-baf4.onrender.com/)

## ✨ Features

- 👥 Add participants manually
- 🎲 Generate random participants using Faker
- 📄 Upload participants from a CSV file
- 🎁 Add gift ideas for participants
- 📅 Configure event name, date, time and location
- 🎄 Set a gift theme
- 🔀 Automatically generate Secret Santa assignments
- 📧 Preview/simulate emails
- 📬 Send assignments directly to participants via email
- 🚀 Deployed on Render

## 🛠️ Tech Stack

- **Python**
- **Django**
- **HTML / CSS / JavaScript**
- **Faker** — random participant generation
- **Gmail SMTP** — email delivery
- **Render** — deployment

## ⚙️ How It Works

The application is divided into three main steps.

### 1. Add Participants

Participants can be added in three different ways:

- Manually
- Using randomly generated Faker data
- By uploading a CSV file

Each participant requires a full name and email address. Gift ideas are optional.

### 2. Configure the Event

The organizer provides information about the Secret Santa event:

- Event name
- Date
- Time
- Location
- Gift theme

### 3. Generate Results

The application shuffles the participants and creates a cyclic assignment.

For example:

```text
Alice → Bob
Bob → Charlie
Charlie → David
David → Alice
```

This guarantees that no participant is assigned to themselves as long as there are at least two participants.

The generated assignments are then used to prepare individual emails.

## 📧 Email Delivery

Emails are sent using Django's built-in email functionality and Gmail SMTP.

Each participant receives an email containing:

- Their Secret Santa recipient
- The gift theme
- Their recipient's gift ideas

Email credentials are stored in environment variables and are not included in the repository.

## 🚀 Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/kolyapisarenko/Secret-Santa.git
cd secret-santa
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create environment variables

Create a `.env` file and add the required email configuration:

```env
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## 🔐 Environment Variables

The application uses environment variables for sensitive email credentials.

Required variables:

```text
EMAIL_HOST_USER
EMAIL_HOST_PASSWORD
```

The `.env` file should never be committed to the repository.

## 📂 Project Structure

```text
secret-santa/
│
├── secret_santa/
│   ├── templates/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── scripts/
│   ├── generate_participants.py
│   └── secret_santa_algorithm.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## 📸 Screenshots

![Participants Input (Manual form)](assets/main_manual.png)
![Participants Input (File form)](assets/main_file.png)
![Participants Input (Generate)](assets/main_generate.png)

## 💡 What I Learned

This project was created as a way to learn Django and build something practical with it.

While working on the project I practiced:

- Django project and app structure
- URL routing
- Views and templates
- Django Forms
- Models and migrations
- Django Sessions
- Form validation
- File uploads
- CSV processing
- Email integration
- Environment variables
- Deployment with Render

## 🔮 Possible Improvements

Some things that could be added in the future:

- More customization options for emails
- Better participant management
- Additional event themes
- Improved CSV validation
- More detailed error handling
- Email delivery status
- Custom email templates

## 📄 License

This project is open source and available under the MIT License.