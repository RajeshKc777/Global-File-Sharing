# File Sharing Website

A Django-based file sharing application that allows users to share files, photos, and URLs with two access modes:
- **Same WiFi Network**: Direct access without code
- **Different Locations**: 4-digit access code required

## Features

- 📁 Share files (any type)
- 🖼️ Share photos with preview
- 🔗 Share URLs
- 🔐 4-digit access code generation
- ⏰ Auto-expiry after 2 days
- 📱 Responsive design

## Installation & Setup

1. **Activate Virtual Environment**
   ```bash
   venv\Scripts\activate
   ```

2. **Install Dependencies**
   ```bash
   pip install django pillow
   ```

3. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

4. **Start Server**
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**
   Open browser at: http://127.0.0.1:8000/

## How to Use

### Sharing Content
1. Go to the home page
2. Select what you want to share (File, Photo, or URL)
3. Upload/enter your content
4. Click "Share Now"
5. Your 4-digit access code will be displayed

### Accessing Content

**Same WiFi Network:**
- Click the access link directly
- No code required

**Different Location:**
- Go to the access link
- Enter the 4-digit code when prompted
- View/download the content

## Project Structure

```
file sharing website/
├── fileshare/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── files/                    # Main application
│   ├── models.py            # SharedItem model
│   ├── views.py             # Business logic
│   ├── forms.py             # Forms
│   └── urls.py              # App URLs
├── templates/               # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── share_result.html
│   ├── verify_code.html
│   └── access_content.html
├── media/uploads/           # Uploaded files storage
├── db.sqlite3              # SQLite database
└── manage.py               # Django management
```

## Technical Details

- **Framework**: Django 5.2.11
- **Database**: SQLite3
- **Image Support**: Pillow 12.1.1
- **Storage**: Local filesystem (media/uploads/)
- **Session**: Used for code verification
- **Expiry**: 2 days from creation

## URLs

- `/` - Home page (share form)
- `/share/<code>/` - Share result page
- `/verify/` - Code verification page
- `/access/<code>/` - Access content page
- `/download/<code>/` - Download file endpoint

## Security Notes

- Files expire after 2 days automatically
- Access codes are 4-digit random numbers
- Same network detection based on IP comparison
- Session-based verification for remote access
- Development server only - not for production
