Step 1 — Create Django Project

Create project folder and open it in VS Code.

Step 2 — Create App

Create one app (example: share).

Step 3 — Register App

Add app inside installed apps list in settings.

Step 4 — Setup Media Folder

Create media folder inside project.

Configure:

Media URL path

Media root storage path

This is where uploaded files and photos will be stored.

Step 5 — Install Image Support

Install Pillow library to allow photo uploads.

Step 6 — Create Upload System (Without Database)

System logic will be:

When user uploads:

Save file or photo inside media folder

Generate share link using filename

Example concept:

website.com/share/filename.ext

Step 7 — Create Pages
Page 1 — Share Page

User can choose:

Upload file

Upload photo

Enter URL

Page 2 — Result Share Page

System shows:

If File → Download button
If Photo → Image preview
If Link → Clickable URL

Step 8 — URL Routing Setup

Routes needed:

Home → Share form

Share result → Show shared item

Step 9 — File Serving Setup

Enable Django development media serving so uploaded files can open in browser.
