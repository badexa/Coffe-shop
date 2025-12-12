# 🏢 Calisto Coffee Shop - Project Overview

## 🎨 Visual Design

### Color Scheme
```
┌─────────────────────────────────────────┐
│ Primary Colors (Coffee Theme)            │
├─────────────────────────────────────────┤
│ ████ #8B4513  - Main Coffee Brown       │
│ ████ #A0522D  - Light Brown             │
│ ████ #6B3410  - Dark Brown              │
│ ████ #D2B48C  - Tan/Beige               │
│ ████ #E6B66B  - Gold Accent             │
│ ████ #FEF8F3  - Cream Background        │
│ ████ #2C1810  - Dark Text               │
└─────────────────────────────────────────┘
```

## 📐 Website Structure

```
                        CALISTO COFFEE SHOP
                             ☕
    ┌─────────────────────────────────────────────────┐
    │           Navigation Bar (Sticky)               │
    │  [Home] [Menu] [About] [Gallery] [Res] [Contact]│
    └─────────────────────────────────────────────────┘
                            │
    ┌───────────────────────────────────────────────────┐
    │                   HERO SECTION                     │
    │              "Premium Coffee & Pastries"           │
    │         [Explore Menu] [Reserve Table]            │
    └───────────────────────────────────────────────────┘
                            │
    ┌───────────────────────────────────────────────────┐
    │            FEATURED ITEMS SECTION                  │
    │     [Card] [Card] [Card]                          │
    │     Coffee  Pastry Beverage                       │
    └───────────────────────────────────────────────────┘
                            │
    ┌───────────────────────────────────────────────────┐
    │         WHY CHOOSE US (4 Benefits)                 │
    │  [Premium] [Atmosphere] [Pastries] [Wi-Fi]       │
    └───────────────────────────────────────────────────┘
                            │
    ┌───────────────────────────────────────────────────┐
    │      CALL-TO-ACTION: "Book Your Table Now"       │
    └───────────────────────────────────────────────────┘
                            │
    ┌─────────────────────────────────────────────────┐
    │                   FOOTER                         │
    │   About | Hours | Follow Us | Contact Info      │
    └─────────────────────────────────────────────────┘
```

## 📄 Page Breakdown

### 1️⃣ **Home Page** (`/`)
```
✓ Hero banner with CTA buttons
✓ Featured menu items (3 cards)
✓ Benefits section (4 cards)
✓ Call-to-action section
✓ Responsive grid layout
```

### 2️⃣ **Menu Page** (`/menu`)
```
☕ Coffee Section
   - Cards for each coffee drink
   - Price, description, image
   - Heart icon (favorite)

🥐 Pastries Section
   - Individual pastry cards
   - Same layout as coffee

🥤 Beverages Section
   - Cold & hot drinks

🍽️ Food Section
   - Light food options
```

### 3️⃣ **About Page** (`/about`)
```
📖 Our Story
   - Company history
   - Mission statement

💎 Our Values
   - Quality card
   - Community card
   - Sustainability card
   - Service card

👥 Meet Our Team
   - Team member cards with photos
   - Names & titles
   - Bio descriptions

✅ Why Choose Us
   - Feature list with icons
   - Checked items
```

### 4️⃣ **Gallery Page** (`/gallery`)
```
🖼️ 8 Image Grid
   - Hover overlay effects
   - Image captions
   - Info section below

Interior | Coffee | Pastries | Latte Art
Seating | Counter | Desserts | Terrace
```

### 5️⃣ **Reservations Page** (`/reservations`)
```
📋 Booking Form
   - Name field
   - Email field
   - Phone field
   - Date picker
   - Time picker
   - Guest count
   - Special requests

ℹ️ Info Box
   - Hours
   - Max group size
   - Confirmation policy
   - Cancellation policy
```

### 6️⃣ **Contact Page** (`/contact`)
```
📧 Left Side: Contact Form
   - Name
   - Email
   - Subject
   - Message textarea
   - Send button

📍 Right Side: Contact Info
   - Address
   - Phone
   - Email
   - Hours
   - Social media links
```

### 🔐 **Admin Pages**

#### Menu Management (`/admin/menu`)
```
[+ Add New Item]

┌─────────────────────────────────────────┐
│ Name │ Category │ Price │ Actions       │
├─────────────────────────────────────────┤
│ Menu items in table format              │
│ [Edit] [Delete] buttons per item        │
└─────────────────────────────────────────┘
```

#### Add/Edit Item (`/admin/menu/add`, `/admin/menu/edit/<id>`)
```
✏️ Form:
   - Item name
   - Description
   - Category
   - Price
   - Image URL
   - [Add Item] / [Update Item] button
```

#### Reservations (`/admin/reservations`)
```
📅 Reservations Table:
   Name | Email | Phone | Date & Time | Guests | Requests | Booked
```

#### Messages (`/admin/messages`)
```
💬 Messages Table:
   Name | Email | Subject | Message | Received Date
```

## 🗄️ Database Schema

```
MenuItem Table
├─ id (Primary Key)
├─ name (String)
├─ description (Text)
├─ price (Float)
├─ category (String) - coffee, pastry, beverage, food
└─ image_url (String)

Reservation Table
├─ id (Primary Key)
├─ name (String)
├─ email (String)
├─ phone (String)
├─ date (String)
├─ time (String)
├─ guests (Integer)
├─ message (Text)
└─ created_at (DateTime)

ContactMessage Table
├─ id (Primary Key)
├─ name (String)
├─ email (String)
├─ subject (String)
├─ message (Text)
└─ created_at (DateTime)
```

## 🎯 Feature Highlights

### Frontend Features ✨
- **Responsive Design**: Mobile → Tablet → Desktop
- **Smooth Animations**: Hover effects, transitions
- **Professional Styling**: Coffee shop aesthetic
- **Interactive Forms**: Validation, error messages
- **Modern Typography**: Google Fonts integration
- **Icon Integration**: Font Awesome 6.4.0
- **Gradient Backgrounds**: Sophisticated visual design
- **Shadow Effects**: Depth and dimension
- **Card-Based Layout**: Modern UI patterns

### Backend Features 🔧
- **Database Management**: SQLite with SQLAlchemy ORM
- **Form Handling**: WTForms with validation
- **CSRF Protection**: Built-in security
- **Menu Management**: Create, Read, Update, Delete
- **Booking System**: Reservation management
- **Contact Management**: Message storage
- **API Endpoint**: JSON menu data (`/api/menu`)
- **Sample Data**: Auto-populated on first run

## 📊 Technology Stack

```
Frontend
├─ HTML5 (semantic markup)
├─ CSS3 (grid, flexbox, variables)
├─ JavaScript (vanilla, no dependencies)
└─ Font Awesome (icons)

Backend
├─ Flask 3.0.0 (web framework)
├─ SQLAlchemy 3.1.1 (ORM)
├─ WTForms 3.1.1 (forms)
└─ Werkzeug 3.0.1 (WSGI)

Database
└─ SQLite (local development)

Fonts & Icons
├─ Playfair Display (headings)
├─ Poppins (body text)
└─ Font Awesome 6.4.0 (icons)
```

## 🎨 Custom CSS Features

```
CSS Variables - Easy customization:
├─ Colors (primary, secondary, accents)
├─ Typography (fonts, sizes)
├─ Spacing (padding, margins)
├─ Border radius (rounded corners)
└─ Shadows (depth effects)

Responsive Breakpoints:
├─ Desktop: > 1200px
├─ Tablet: 768px - 1200px
├─ Mobile: < 768px
└─ Small Mobile: < 480px

Utility Classes:
├─ .container (max-width: 1200px)
├─ .btn, .btn-primary, .btn-secondary
├─ .form, .form-group, .form-input
├─ .section-title, .section-subtitle
└─ Grid layouts (menu-grid, benefits-grid, etc.)
```

## 📈 User Journey

```
Visitor Arrives
    ↓
[Home Page] ← Sees hero & featured items
    ↓ (Click Menu)
[Menu Page] ← Browses items by category
    ↓ (Click About)
[About Page] ← Learns about coffee shop
    ↓ (Click Gallery)
[Gallery Page] ← Sees photos
    ↓ (Click Reservations)
[Reservations] ← Books a table
    ↓ (Click Contact)
[Contact Page] ← Sends message
    ↓
✓ Conversion Complete!
```

## 🔄 Admin Workflow

```
Admin logs in (future feature)
    ↓
[Admin Dashboard]
    ├─ Menu Management
    │  ├─ View all items
    │  ├─ Add new item
    │  ├─ Edit item
    │  └─ Delete item
    ├─ View Reservations
    │  └─ See all bookings
    └─ View Contact Messages
       └─ See customer inquiries
```

## 🎓 Key CSS Classes

```
Navigation
  .navbar, .nav-menu, .nav-link

Layout
  .container, .section-title, .section-subtitle

Cards
  .menu-card, .benefit-card, .value-card, .team-member

Forms
  .form, .form-group, .form-input, .form-label

Typography
  h1, h2, h3, p, .section-title

Utilities
  .btn, .btn-primary, .btn-secondary, .badge

Effects
  Gradients, shadows, hover transforms
```

## 🚀 Performance Considerations

- ✓ Lightweight CSS (no frameworks like Bootstrap)
- ✓ Vanilla JavaScript (no jQuery)
- ✓ Optimized images (using placeholders initially)
- ✓ CSS Grid/Flexbox (modern layouts)
- ✓ Mobile-first approach
- ✓ Semantic HTML5
- ✓ Efficient database queries

---

**This comprehensive website gives your coffee shop a professional, modern online presence!** ☕

For questions or customization, see `README.md` and `SETUP_GUIDE.md`