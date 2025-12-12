# ⚡ Quick Start - Calisto Coffee Shop

## Prerequisites ✓
- **Python 3.7+** installed and in PATH
- **PowerShell** or **Command Prompt**

## 🚀 Fastest Way to Start

### Option 1: PowerShell (Recommended)
1. Open **PowerShell** in the project folder
2. Run: `.\RUN_APP.ps1`
3. Open browser to: **http://localhost:5000**

### Option 2: Command Prompt (Batch)
1. Open **Command Prompt** (cmd.exe) in the project folder
2. Run: `RUN_APP.bat`
3. Open browser to: **http://localhost:5000**

### Option 3: Manual Setup
1. Create virtual environment:
   ```
   python -m venv venv
   ```

2. Activate it:
   ```
   # PowerShell:
   .\venv\Scripts\Activate.ps1
   
   # Command Prompt:
   venv\Scripts\activate.bat
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run app:
   ```
   python app.py
   ```

5. Visit: **http://localhost:5000**

## 🌐 Default Pages

| Page | URL |
|------|-----|
| Home | http://localhost:5000 |
| Menu | http://localhost:5000/menu |
| About | http://localhost:5000/about |
| Gallery | http://localhost:5000/gallery |
| Reservations | http://localhost:5000/reservations |
| Contact | http://localhost:5000/contact |
| **Admin Menu** | http://localhost:5000/admin/menu |

## ✅ What to Do First

1. **Add Menu Items**
   - Go to: http://localhost:5000/admin/menu
   - Click: "+ Add New Item"
   - Fill in coffee shop items

2. **Replace Images**
   - Find image placeholder URLs in your browser
   - Replace with real image URLs

3. **Update Business Info**
   - Edit `templates/base.html`
   - Update hours, address, phone, email

4. **Test Forms**
   - Try making a reservation
   - Try submitting contact form
   - Check admin pages to see data saved

## 🔧 Common Issues

### Issue: "Python not found"
**Solution**: Install Python from https://www.python.org/downloads/
- Check "Add Python to PATH" during installation
- Restart PowerShell/CMD after install

### Issue: "Permission Denied" on .ps1
**Solution**: Run PowerShell as Administrator, then:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Port 5000 already in use
**Solution**: Edit `app.py` last line:
```python
app.run(debug=True, port=5001)  # Use 5001 instead
```

### Issue: Database errors
**Solution**: Delete `calisto.db` and restart app - it will recreate

## 📁 Project Files

```
Calisto/
├── app.py                  ← Main application
├── requirements.txt        ← Python packages
├── RUN_APP.ps1            ← PowerShell starter
├── RUN_APP.bat            ← Command prompt starter
├── templates/              ← HTML pages
├── static/
│   ├── css/style.css       ← All styling
│   ├── js/main.js          ← JavaScript
│   └── images/             ← Your images here
├── README.md               ← Full documentation
├── SETUP_GUIDE.md          ← Detailed setup
└── PROJECT_OVERVIEW.md     ← Visual guide
```

## 💡 Tips

- **Stop the app**: Press `Ctrl + C` in the terminal
- **Restart the app**: Close terminal and run again
- **Test on mobile**: Go to browser DevTools (F12) → Toggle Device Toolbar
- **Clear cache**: Ctrl + Shift + R (or Cmd + Shift + R on Mac)

## 🎯 Next Steps After Running

1. ✅ Verify all pages load
2. ✅ Add some menu items via admin
3. ✅ Test the forms (reservations, contact)
4. ✅ Replace placeholder images
5. ✅ Update business information
6. ✅ Check mobile responsiveness

## 📞 Need Help?

- **Read**: `README.md` for complete documentation
- **Check**: `PROJECT_OVERVIEW.md` for visual layout
- **See**: `SETUP_GUIDE.md` for detailed customization
- **Flask docs**: https://flask.palletsprojects.com/

## ✨ You're All Set!

Your beautiful Calisto Coffee Shop website is ready to customize and deploy!

**Happy coding! ☕**