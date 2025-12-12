# 🚀 Quick Setup Guide - Calisto Coffee Shop

## Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

## Step-by-Step Setup

### 1️⃣ Install Dependencies
Open PowerShell in the project directory and run:
```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Application
```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 3️⃣ Access the Website
Open your browser and go to: **http://localhost:5000**

## 📍 Important URLs

| Page | URL | Purpose |
|------|-----|---------|
| Home | http://localhost:5000/ | Main landing page |
| Menu | http://localhost:5000/menu | Browse all items |
| About | http://localhost:5000/about | About the shop |
| Gallery | http://localhost:5000/gallery | Photo gallery |
| Reservations | http://localhost:5000/reservations | Book a table |
| Contact | http://localhost:5000/contact | Contact form |
| **Admin Menu** | http://localhost:5000/admin/menu | Manage menu items |
| **Admin Reservations** | http://localhost:5000/admin/reservations | View bookings |
| **Admin Messages** | http://localhost:5000/admin/messages | View contacts |
| API | http://localhost:5000/api/menu | JSON menu data |

## ⚙️ Customization Checklist

### 1. **Update Business Details**
Edit `templates/base.html` footer section:
- [ ] Change phone number
- [ ] Update email address
- [ ] Modify business hours
- [ ] Update address
- [ ] Add social media links

### 2. **Add Menu Items**
Navigate to: http://localhost:5000/admin/menu
- [ ] Click "Add New Item"
- [ ] Fill in: Name, Description, Price, Category
- [ ] Add image URLs

### 3. **Update Images**
Replace placeholder images:
- [ ] Prepare your images (coffee shop, products, etc.)
- [ ] Store in `/static/images/`
- [ ] Update image URLs in admin panel

### 4. **Customize Colors**
Edit `/static/css/style.css` - `:root` section:
```css
--primary-color: #8B4513;      /* Change this */
--accent-color: #E6B66B;       /* And this */
```

### 5. **Update Text Content**
Edit individual template files:
- `templates/index.html` - Home page copy
- `templates/about.html` - About section
- `templates/gallery.html` - Gallery descriptions

## 🔧 Troubleshooting

### Port Already in Use
If port 5000 is busy, modify `app.py`:
```python
app.run(debug=True, port=5001)  # Use 5001 instead
```

### Database Issues
Delete `calisto.db` and restart - it will recreate:
```bash
Remove-Item .\calisto.db
python app.py
```

### Module Not Found
Reinstall dependencies:
```bash
pip install --upgrade -r requirements.txt
```

## 📁 File Locations

| File | Purpose |
|------|---------|
| `app.py` | Main application file |
| `templates/` | HTML pages |
| `static/css/style.css` | Styling |
| `static/js/main.js` | JavaScript |
| `static/images/` | Your images here |
| `calisto.db` | Database file |

## 🎨 Color Palette

```
Primary Brown:    #8B4513 (Coffee color)
Light Brown:      #A0522D
Dark Brown:       #6B3410
Tan/Beige:        #D2B48C
Gold Accent:      #E6B66B
Cream:            #FEF8F3
Text Dark:        #2C1810
```

## 📱 Responsive Breakpoints

- **Mobile**: < 480px (optimized)
- **Tablet**: 480px - 768px
- **Small Desktop**: 768px - 1200px
- **Full Desktop**: > 1200px

## 🎯 Next Features to Add

- [ ] User accounts & loyalty program
- [ ] Online ordering system
- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] Admin authentication
- [ ] Image upload functionality
- [ ] Search functionality
- [ ] Menu filters

## 💡 Tips

1. **Backup your work**: Keep a copy of `calisto.db` before making major changes
2. **Test on mobile**: Use browser DevTools (F12) to test mobile view
3. **Check logs**: Watch the console for any errors
4. **Cache issues**: Press Ctrl+Shift+R to hard refresh browser cache

## 🆘 Need Help?

- Check `README.md` for detailed documentation
- Review Flask documentation: https://flask.palletsprojects.com/
- Check console error messages (in browser DevTools)
- Look for Python errors in terminal

## ✅ Launch Checklist

Before going live:
- [ ] All menu items added
- [ ] Real images uploaded
- [ ] Business info updated
- [ ] Contact email configured
- [ ] Tested all forms
- [ ] Mobile responsive verified
- [ ] Links all working
- [ ] Database backed up
- [ ] Security settings reviewed

---

**Happy brewing! ☕**