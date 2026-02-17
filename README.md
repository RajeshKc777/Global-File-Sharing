# 🌐 Global File Sharing

A Django-based file sharing application that enables seamless sharing of files, photos, and URLs across different networks with smart access control.

## ✨ Features

- 📁 **File Sharing** - Share any file type
- 🖼️ **Photo Sharing** - Upload and preview images
- 🔗 **URL Sharing** - Share web links
- 🏠 **Local Network Browsing** - View all shared items on same WiFi
- 🔐 **Smart Access Control** - Auto-detects same network vs remote access
- 🔢 **4-Digit Code** - Secure access for remote users
- ⏰ **Auto-Expiry** - Files automatically expire after 2 days
- 📱 **Responsive Design** - Works on all devices

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/RajeshKc777/Global-File-Sharing.git
   cd Global-File-Sharing
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   ```
   http://127.0.0.1:8000/
   ```

## 📖 How to Use

### Sharing Content

1. Navigate to the home page
2. Select content type (File/Photo/URL)
3. Upload or enter your content
4. Click "Share Now"
5. Get your unique 4-digit access code

### Accessing Shared Content

**Same WiFi Network:**
- Browse all local shares at `/local/`
- Click any item to access directly (no code needed)

**Different Network:**
- Use the provided access link
- Enter the 4-digit code when prompted
- View or download the content

## 🏗️ Project Structure

```
Global-File-Sharing/
├── files/                  # Main Django app
│   ├── models.py          # SharedItem model
│   ├── views.py           # View logic
│   ├── forms.py           # Form handling
│   └── urls.py            # App URLs
├── fileshare/             # Project settings
│   ├── settings.py        # Configuration
│   ├── urls.py            # Root URLs
│   └── wsgi.py            # WSGI config
├── templates/             # HTML templates
│   ├── home.html          # Upload page
│   ├── local_shares.html  # Local network view
│   ├── share_result.html  # Success page
│   ├── verify_code.html   # Code entry
│   └── access_content.html # Content display
├── media/uploads/         # File storage
├── manage.py              # Django CLI
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

## 🔧 Technical Stack

- **Framework:** Django 5.1.4
- **Database:** SQLite3
- **Image Processing:** Pillow 11.0.0
- **Storage:** Local filesystem
- **Session Management:** Django sessions

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET/POST | Home page & upload |
| `/share/<code>/` | GET | Share result page |
| `/verify/` | POST | Code verification |
| `/access/<code>/` | GET | Access content |
| `/download/<code>/` | GET | Download file |
| `/local/` | GET | Browse local shares |

## 🔒 Security Features

- 4-digit random access codes
- IP-based network detection
- Session-based verification
- Automatic file expiry (2 days)
- Secure file handling

## ⚙️ Configuration

Edit `fileshare/settings.py` for:
- Database settings
- Media file location
- Session timeout
- Allowed hosts

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Rajesh KC**
- GitHub: [@RajeshKc777](https://github.com/RajeshKc777)

## 🐛 Issues

Found a bug? Please open an issue on GitHub.

## ⚠️ Note

This application is designed for development/local network use. For production deployment, additional security measures and configurations are required.
