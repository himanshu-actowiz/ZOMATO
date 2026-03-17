import json
import mysql.connector


def make_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='actowiz',
        database='ZOMATO'
    )
    return conn

def create(table_name: str):
    q = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            restaurant_id       VARCHAR(100),
            restaurant_name     VARCHAR(255),
            city_name           VARCHAR(100),
            country_name        VARCHAR(100),
            zipcode             VARCHAR(20),
            cuisine             VARCHAR(100),
            menu_ID             VARCHAR(100),
            menu_name           VARCHAR(255),
            category_ID         VARCHAR(100),
            category_name       VARCHAR(255),
            item_details        JSON
        )
    """
    conn = make_connection()
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()
    conn.close()

def fetch():
    pass

def insert_into_db(table_name: str, data: dict):
    rows = []

    restaurant_info = {
        'restaurant_id':   data.get('restaurant_id'),
        'restaurant_name': data.get('restaurant_name'),
        'city_name':       data.get('City_name'),
        'country_name':    data.get('Country_name'),
        'zipcode':         data.get('zipcode'),
    }

    cuisines = data.get('cuisine', [])
    cuisine_str = ', '.join([c if isinstance(c, str) else c.get('name', str(c)) for c in cuisines])

    for menu in data.get('Restaurant_Menu', []):
        for category in menu.get('category', []):
            for item in category.get('Items', []):
                row = {
                    **restaurant_info,
                    'cuisine':       cuisine_str,
                    'menu_ID':       menu.get('menu_ID'),
                    'menu_name':     menu.get('menu_name'),
                    'category_ID':   category.get('category_ID'),
                    'category_name': category.get('category_name'),
                    'item_details':  json.dumps(item.get('item_details', {})),
                }
                rows.append(row)

    if not rows:
        return

    cols = ', '.join(rows[0].keys())
    vals = ', '.join(['%s'] * len(rows[0]))
    q = f"INSERT INTO {table_name} ({cols}) VALUES ({vals})"

    conn = make_connection()
    cursor = conn.cursor()
    cursor.executemany(q, [tuple(r.values()) for r in rows])
    conn.commit()
    conn.close()


if __name__ == '__main__':
    pass