# 🚀 Animake Studios - Full Setup Guide

## ✅ What's New - Database & Backend

Your website now has:
- ✅ **JSON-based NoSQL database** for contact submissions
- ✅ **Python Flask backend** API server
- ✅ **Fully functional contact form** with validation
- ✅ **Admin dashboard** to view all submissions
- ✅ **Real-time statistics** and filtering

---

## 📦 Installation

### Step 1: Install Python Dependencies

Open PowerShell or Command Prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- flask-cors (CORS support)

---

## 🎯 Running the Website

### Method 1: Full Server (Recommended) ⭐

**Double-click `run-server.bat`** OR run:

```bash
python server.py
```

This starts:
- Backend API server on **http://localhost:3000**
- Serves your website files
- Handles contact form submissions
- Stores data in JSON file (`data/contact_submissions.json`)

**Access:**
- Website: http://localhost:3000
- Admin Dashboard: http://localhost:3000/admin.html

---

### Method 2: Manual Start

```bash
# Install dependencies first (one time)
pip install -r requirements.txt

# Start the server
python server.py
```

---

## 📧 Contact Form Features

### For Users:
- ✅ Name, Email, Message validation
- ✅ Email format validation
- ✅ Success/error messages
- ✅ Prevents double submission
- ✅ Auto-clears form on success

### For Admin:
- ✅ View all submissions at `/admin.html`
- ✅ Filter by read/unread
- ✅ Mark submissions as read
- ✅ Delete submissions
- ✅ View statistics (total, unread, read)
- ✅ Auto-refresh every 30 seconds

---

## 🗄️ Database Structure

Submissions are stored in: `data/contact_submissions.json`

**Format:**
```json
[
  {
    "id": "20260222123456789012",
    "name": "John Doe",
    "email": "john@example.com",
    "message": "Hello, I'm interested in your services...",
    "timestamp": "2026-02-22T12:34:56.789012",
    "read": false
  }
]
```

---

## 🔧 API Endpoints

### Submit Contact Form
```
POST /api/submit-contact
Body: { "name": "...", "email": "...", "message": "..." }
```

### Get All Submissions (Admin)
```
GET /api/submissions
```

### Get Statistics
```
GET /api/stats
```

### Mark as Read
```
PUT /api/submission/{id}/read
```

### Delete Submission
```
DELETE /api/submission/{id}
```

---

## 📁 File Structure

```
animakestudios/
├── server.py              ← Backend server (Flask)
├── requirements.txt        ← Python dependencies
├── run-server.bat         ← Quick start script
├── admin.html             ← Admin dashboard
├── data/                  ← JSON database folder
│   └── contact_submissions.json
├── assets/
│   └── js/
│       └── contact-form.js  ← Shared contact form handler
└── [other HTML files]
```

---

## 🎨 Admin Dashboard Features

1. **Statistics Cards**
   - Total submissions
   - Unread count
   - Read count

2. **Filtering**
   - View all submissions
   - View only unread
   - View only read

3. **Actions**
   - Mark as read
   - Delete individual submissions
   - Delete all read submissions
   - Refresh data

4. **Auto-refresh**
   - Updates every 30 seconds automatically

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "Port 3000 already in use"
Edit `server.py` and change port:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change 3000 to 8080
```

### Contact form not working
1. Make sure `server.py` is running
2. Check browser console (F12) for errors
3. Verify API URL is correct (should be `http://localhost:3000/api/submit-contact`)

### Admin page shows "Error loading submissions"
- Make sure `server.py` is running
- Check that `data/` folder exists
- Verify JSON file permissions

---

## 🔒 Security Notes

- Admin page has no authentication (add if needed for production)
- Data stored locally in JSON file
- CORS enabled for local development
- For production, add authentication and use a proper database

---

## 📝 Next Steps

1. **Add Authentication** (optional)
   - Protect admin page with login
   - Add password protection

2. **Email Notifications** (optional)
   - Send email when new submission arrives
   - Use SMTP or email service

3. **Export Data** (optional)
   - Export submissions to CSV/Excel
   - Add export button in admin

4. **Production Deployment**
   - Use proper database (PostgreSQL, MongoDB)
   - Add authentication
   - Use environment variables for config
   - Deploy to cloud (Heroku, AWS, etc.)

---

**Your website is now fully functional with database support!** 🎉
