#!/usr/bin/env python
"""Script to update menu item categories to new structure"""

from app import app, db, MenuItem

# Category mapping from old to new
category_map = {
    'coffee': 'coffee classique',
    'pastry': 'family frappe',
    'beverage': 'calisto cocktails',
    'food': 'family chocolat'
}

with app.app_context():
    # Get all items
    items = MenuItem.query.all()
    
    if not items:
        print("No items found in database.")
    else:
        print(f"Found {len(items)} items. Updating categories...")
        
        for item in items:
            old_category = item.category
            new_category = category_map.get(old_category, 'coffee classique')  # default fallback
            item.category = new_category
            print(f"  {item.name}: {old_category} → {new_category}")
        
        db.session.commit()
        print("\n✅ All categories updated successfully!")