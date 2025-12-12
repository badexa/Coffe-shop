# 📋 File Manifest - Calisto Coffee Shop

Complete list of all project files and their purposes.

## 📑 Documentation Files

### `README.md`
- Complete project documentation
- Features overview
- Installation instructions
- Page descriptions
- Customization guide
- Technology stack
- **Read this first!**

### `QUICK_START.md`
- Fast setup instructions
- Common issues & fixes
- First steps checklist
- Tips and tricks
- **For first-time users**

### `SETUP_GUIDE.md`
- Step-by-step setup
- URL reference
- Customization checklist
- File locations
- Launch checklist
- **Detailed setup instructions**

### `PROJECT_OVERVIEW.md`
- Visual design guide
- Color palette
- Page structure diagrams
- Database schema
- Feature highlights
- **See the big picture**

### `FILE_MANIFEST.md`
- This file
- Complete file listing
- Purpose of each file
- **Navigation guide**

## 🐍 Backend Files

### `app.py` (MAIN APPLICATION)
**Purpose**: Flask web application
**Key Components**:
- Database models (MenuItem, Reservation, ContactMessage)
- Flask routes for all pages
- Form definitions (WTForms)
- Admin functionality
- API endpoint
- Auto-initializes database

**Key Functions**:
- `index()` - Home page
- `menu()` - Menu page
- `about()` - About page
- `gallery()` - Gallery page
- `reservations()` - Booking page
- `contact()` - Contact form
- `admin_menu()` - Menu management
- `admin_reservations()` - View reservations
- `admin_messages()` - View messages
- `api_menu()` - JSON API

### `requirements.txt` (DEPENDENCIES)
**Purpose**: Python packages needed
**Packages**:
- Flask 3.0.0
- Flask-SQLAlchemy 3.1.1
- Flask-WTF 1.2.1
- WTForms 3.1.1
- email-validator 2.1.0
- Werkzeug 3.0.1

## 🌐 Frontend Files

### HTML Templates (`/templates/`)

#### `base.html` (LAYOUT TEMPLATE)
- Navigation bar (sticky)
- Flash message display
- Footer with info
- Navigation links to all pages
- Social media links
- Footer content
- **Inherited by all pages**

#### `index.html` (HOME PAGE)
- Hero section
- Featured items display
- Benefits section (4 cards)
- Call-to-action section
- Links to menu and reservations

#### `menu.html` (MENU PAGE)
- Menu organized by categories
- Coffee section
- Pastries section
- Beverages section
- Food section
- Menu cards with images, prices, descriptions

#### `about.html` (ABOUT PAGE)
- Our story section
- Values/mission cards
- Team member cards
- Why choose us feature list
- Company mission

#### `gallery.html` (GALLERY PAGE)
- 8-image grid gallery
- Hover overlay effects
- Gallery info section
- Image captions

#### `reservations.html` (BOOKING PAGE)
- Reservation form with fields:
  - Name, email, phone
  - Date, time, guest count
  - Special requests
- Form validation
- Info box with policies
- Reservation details

#### `contact.html` (CONTACT PAGE)
- Contact form (left column)
  - Name, email, subject, message
- Contact info (right column)
  - Address, phone, email
  - Business hours
  - Social media links

### Admin Templates (`/templates/admin/`)

#### `menu.html` (ADMIN MENU LIST)
- Table of all menu items
- Edit/Delete buttons
- Add new item button
- Item details display

#### `add_item.html` (ADD MENU ITEM)
- Form to add new item
- Name, description, category
- Price, image URL fields
- Submit button

#### `edit_item.html` (EDIT MENU ITEM)
- Pre-filled form with item data
- Same fields as add_item
- Update button
- Cancel button

#### `reservations.html` (VIEW RESERVATIONS)
- Table of all bookings
- Customer info
- Reservation details
- Sort by date

#### `messages.html` (VIEW MESSAGES)
- Table of contact messages
- Sender info
- Message preview
- Received date

## 🎨 Static Files

### CSS (`/static/css/`)

#### `style.css` (MAIN STYLESHEET)
**Size**: ~24KB
**Features**:
- CSS variables for theming
- Responsive grid layouts
- Component styles:
  - Navigation
  - Buttons
  - Forms
  - Cards
  - Hero section
  - Footer
  - Admin tables
- Media queries for responsive design
- Animations and transitions
- Color scheme (brown/tan/cream)
- Typography
- Spacing system
- Shadow effects

**Key Sections**:
```
:root - Variables
Global styles
Typography
Buttons
Navigation
Forms
Hero section
Sections & Cards
Menu/Gallery
Admin styles
Responsive breakpoints
```

### JavaScript (`/static/js/`)

#### `main.js` (JAVASCRIPT)
**Size**: ~4KB
**Features**:
- Smooth scroll navigation
- Auto-hide alerts
- Form validation
- Favorite button interactivity
- Scroll animations
- Mobile menu toggle
- Date picker initialization
- Utility functions

**Key Functions**:
- `formatCurrency()` - Money formatting
- `formatDate()` - Date formatting
- Alert auto-dismiss
- Active nav link highlighting

### Images (`/static/images/`)
- **Purpose**: Store your real images here
- **Currently**: Using placeholder URLs
- **To use**: Upload images and update URLs in admin

## 📁 Folder Structure

```
Calisto/
│
├── Documentation
│   ├── README.md                ← Start here
│   ├── QUICK_START.md
│   ├── SETUP_GUIDE.md
│   ├── PROJECT_OVERVIEW.md
│   └── FILE_MANIFEST.md        ← You are here
│
├── Startup Scripts
│   ├── RUN_APP.ps1             ← PowerShell
│   └── RUN_APP.bat             ← Command Prompt
│
├── Backend
│   ├── app.py                  ← Main application
│   └── requirements.txt        ← Dependencies
│
├── Frontend
│   ├── templates/              ← HTML files
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── about.html
│   │   ├── gallery.html
│   │   ├── reservations.html
│   │   ├── contact.html
│   │   └── admin/
│   │       ├── menu.html
│   │       ├── add_item.html
│   │       ├── edit_item.html
│   │       ├── reservations.html
│   │       └── messages.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css       ← All styling
│       ├── js/
│       │   └── main.js         ← JavaScript
│       └── images/             ← Your images go here
│
├── Configuration
│   └── .gitignore              ← Git ignore rules
│
└── Database
    └── calisto.db              ← Auto-created SQLite
```

## 🔄 File Relationships

```
app.py (Backend)
  └─ Serves templates and handles requests

base.html (Template Master)
  ├─ index.html (Home)
  ├─ menu.html (Menu)
  ├─ about.html (About)
  ├─ gallery.html (Gallery)
  ├─ reservations.html (Booking)
  ├─ contact.html (Contact)
  └─ admin/*.html (Admin pages)

style.css (Styling)
  └─ Applied to all templates

main.js (Functionality)
  └─ Loaded in base.html
```

## 📊 File Statistics

| File Type | Count | Purpose |
|-----------|-------|---------|
| Python | 1 | Backend application |
| HTML | 13 | Frontend pages |
| CSS | 1 | Styling (24KB) |
| JavaScript | 1 | Interactivity (4KB) |
| Documentation | 5 | Guides & references |
| Config | 2 | Git & startup scripts |
| **Total** | **23** | |

## 🎯 Which File to Edit?

### I want to change...
- **Colors/Styling** → Edit `static/css/style.css`
- **Page Content** → Edit `templates/[page].html`
- **Business Info** → Edit `templates/base.html` (footer) and `contact.html`
- **Images** → Update URLs in templates or admin
- **Form Fields** → Edit `app.py` (forms) and `templates/[page].html`
- **Functionality** → Edit `app.py`
- **Interactions** → Edit `static/js/main.js`

## 📦 Version Information

```
Python:        3.7+
Flask:         3.0.0
SQLAlchemy:    3.1.1
WTForms:       3.1.1
Bootstrap:     None (custom CSS)
jQuery:        None (vanilla JS)
Node:          Not required
```

## 🔐 File Permissions

| File | Write | Delete | Backup |
|------|-------|--------|--------|
| app.py | ✓ | ✓ | ✓ |
| requirements.txt | ✓ | ⚠️ | ✓ |
| templates/ | ✓ | ✓ | ✓ |
| static/css/style.css | ✓ | ✓ | ✓ |
| calisto.db | ✓ | ⚠️ | ⚠️ |
| .gitignore | ⚠️ | ⚠️ | ✓ |

⚠️ = Be careful with these

## 📈 Next Steps

1. **Read**: `README.md` for complete info
2. **Setup**: Use `QUICK_START.md` to launch
3. **Customize**: Follow `SETUP_GUIDE.md`
4. **Understand**: Review `PROJECT_OVERVIEW.md`
5. **Edit**: Use this manifest to find files

## 🚀 Deployment Files (Coming)

When deploying, you'll also need:
- `wsgi.py` - WSGI server entry point
- `Procfile` - For Heroku deployment
- `.env` - Environment variables
- `gunicorn` - Production server

---

**Happy coding! ☕**

For questions about specific files, refer to the relevant documentation.