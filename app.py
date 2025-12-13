from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, IntegerField, FloatField, SubmitField, TextAreaField, PasswordField
from wtforms.validators import DataRequired, Email, NumberRange
from functools import lru_cache, wraps
import os
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-this-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///calisto.db')
# Fix for PostgreSQL connection string
if app.config['SQLALCHEMY_DATABASE_URI'] and app.config['SQLALCHEMY_DATABASE_URI'].startswith('postgres://'):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace('postgres://', 'postgresql://', 1)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 31536000
app.config['JSON_SORT_KEYS'] = False

UPLOAD_FOLDER = os.path.join('static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

db = SQLAlchemy(app)

# Simple query cache for menu items (5 minute expiry)
_menu_cache = {}
_cache_timestamp = {}

def get_cached_menu_items():
    import time
    current_time = time.time()
    if 'menu_items' in _menu_cache and 'menu_items' in _cache_timestamp:
        if current_time - _cache_timestamp['menu_items'] < 300:
            return _menu_cache['menu_items']
    
    items = {
        'family_frappe': MenuItem.query.filter_by(category='family frappe').all(),
        'coffee_classique': MenuItem.query.filter_by(category='coffee classique').all(),
        'calisto_cocktails': MenuItem.query.filter_by(category='calisto cocktails').all(),
        'cappuccino': MenuItem.query.filter_by(category='cappuccino').all(),
        'ice_latte': MenuItem.query.filter_by(category='ice latte').all(),
        'family_chocolat': MenuItem.query.filter_by(category='family chocolat').all(),
    }
    _menu_cache['menu_items'] = items
    _cache_timestamp['menu_items'] = current_time
    return items

def invalidate_menu_cache():
    _menu_cache.pop('menu_items', None)
    _cache_timestamp.pop('menu_items', None)

# Database Models
class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)  # coffee, pastry, beverage, food
    image_url = db.Column(db.String(200), default='placeholder.jpg')
    
    def __repr__(self):
        return f'<MenuItem {self.name}>'

class ContactMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ContactMessage from {self.name}>'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Forms
class MenuItemForm(FlaskForm):
    name = StringField('Item Name', validators=[DataRequired()])
    description = TextAreaField('Description')
    price = FloatField('Price', validators=[DataRequired()])
    category = StringField('Category', validators=[DataRequired()])
    image = FileField('Upload Image', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Images only!')])
    submit = SubmitField('Add Item')

class ContactForm(FlaskForm):
    name = StringField('Your Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    subject = StringField('Subject', validators=[DataRequired()])
    message = TextAreaField('Message', validators=[DataRequired()])
    submit = SubmitField('Send Message')

class AdminLoginForm(FlaskForm):
    password = PasswordField('Admin Password', validators=[DataRequired()])
    submit = SubmitField('Login')

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            flash('Please login to access admin panel', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    featured_items = MenuItem.query.limit(3).all()
    return render_template('index.html', featured_items=featured_items)

@app.route('/menu')
def menu():
    items = get_cached_menu_items()
    return render_template('menu.html', **items)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        message = ContactMessage(
            name=form.name.data,
            email=form.email.data,
            subject=form.subject.data,
            message=form.message.data
        )
        db.session.add(message)
        db.session.commit()
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', form=form)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    form = AdminLoginForm()
    if form.validate_on_submit():
        admin_password = os.environ.get('ADMIN_PASSWORD', 'admin123')
        if form.password.data == admin_password:
            session['admin_logged_in'] = True
            flash('Welcome to Admin Panel!', 'success')
            return redirect(url_for('admin_menu'))
        else:
            flash('Invalid password', 'danger')
    return render_template('admin/login.html', form=form)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('You have been logged out', 'success')
    return redirect(url_for('index'))

# Admin Routes
@app.route('/admin/menu')
@login_required
def admin_menu():
    items = MenuItem.query.all()
    return render_template('admin/menu.html', items=items)

@app.route('/admin/menu/add', methods=['GET', 'POST'])
@login_required
def add_menu_item():
    form = MenuItemForm()
    if form.validate_on_submit():
        image_filename = 'placeholder.jpg'
        if form.image.data and allowed_file(form.image.data.filename):
            file = form.image.data
            filename = secure_filename(file.filename)
            filename = f"{datetime.now().timestamp()}_{filename}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            image_filename = filename
        
        item = MenuItem(
            name=form.name.data,
            description=form.description.data,
            price=form.price.data,
            category=form.category.data,
            image_url=image_filename
        )
        db.session.add(item)
        db.session.commit()
        invalidate_menu_cache()
        flash('Menu item added successfully!', 'success')
        return redirect(url_for('admin_menu'))
    return render_template('admin/add_item.html', form=form)

@app.route('/admin/menu/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_menu_item(id):
    item = MenuItem.query.get_or_404(id)
    form = MenuItemForm()
    if form.validate_on_submit():
        item.name = form.name.data
        item.description = form.description.data
        item.price = form.price.data
        item.category = form.category.data
        
        if form.image.data and allowed_file(form.image.data.filename):
            file = form.image.data
            filename = secure_filename(file.filename)
            filename = f"{datetime.now().timestamp()}_{filename}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            item.image_url = filename
        
        db.session.commit()
        invalidate_menu_cache()
        flash('Menu item updated successfully!', 'success')
        return redirect(url_for('admin_menu'))
    elif request.method == 'GET':
        form.name.data = item.name
        form.description.data = item.description
        form.price.data = item.price
        form.category.data = item.category
    return render_template('admin/edit_item.html', form=form, item=item)

@app.route('/admin/menu/delete/<int:id>')
@login_required
def delete_menu_item(id):
    item = MenuItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    invalidate_menu_cache()
    flash('Menu item deleted successfully!', 'success')
    return redirect(url_for('admin_menu'))

@app.route('/admin/messages')
@login_required
def admin_messages():
    messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    return render_template('admin/messages.html', messages=messages)

@app.route('/api/menu')
def api_menu():
    items = MenuItem.query.all()
    return jsonify([{
        'id': item.id,
        'name': item.name,
        'description': item.description,
        'price': item.price,
        'category': item.category,
        'image_url': item.image_url
    } for item in items])

# Initialize database and add sample data
def init_db():
    with app.app_context():
        db.create_all()
        if MenuItem.query.count() == 0:
            sample_items = [
                MenuItem(name='Coffee Classique', description='Our signature classic coffee, expertly brewed', price=3.00, category='coffee', image_url='placeholder.jpg'),
                MenuItem(name='Cappuccino', description='Rich espresso with creamy steamed milk', price=3.50, category='coffee', image_url='placeholder.jpg'),
                MenuItem(name='Ice Latte', description='Smooth and refreshing iced latte', price=3.75, category='coffee', image_url='placeholder.jpg'),
                MenuItem(name='Family Frappe', description='Perfect for sharing, creamy and cold', price=5.50, category='beverage', image_url='placeholder.jpg'),
                MenuItem(name='Family Chocolat', description='Rich hot chocolate for the whole family', price=5.00, category='beverage', image_url='placeholder.jpg'),
                MenuItem(name='Calisto Cocktails', description='Special signature cocktails', price=7.00, category='beverage', image_url='placeholder.jpg'),
            ]
            for item in sample_items:
                db.session.add(item)
            db.session.commit()

if __name__ == '__main__':
    init_db()
    # Get host and port from environment for Render
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)