import json
from utils import read_normal_files
from db_config import create , insert_into_db

base_path = r"C:\Users\hemanshu.marwadi\Desktop\Himanshu Marwadi\Restaurants\ZOMATO"
TABLE_NAME = 'restaurant'

def extract_data(json_data:str):
    result = {}
    cuisines = json_data.get('page_data',{}).get('sections',{}).get('SECTION_RES_HEADER_DETAILS',{}).get('CUISINES',{})
    result['restaurant_name'] = json_data.get('page_data',{}).get('sections',{}).get('SECTION_BASIC_INFO',{}).get('name')
    result['restaurant_id'] = json_data.get('page_data',{}).get('sections',{}).get('SECTION_BASIC_INFO',{}).get('res_id')
    result['City_name'] = json_data.get('page_data',{}).get('sections',{}).get('SECTION_RES_CONTACT',{}).get('city_name')
    result['Country_name'] = json_data.get('page_data',{}).get('sections',{}).get('SECTION_RES_CONTACT',{}).get('country_name')
    result['zipcode'] = json_data.get('page_data',{}).get('sections',{}).get('SECTION_RES_CONTACT',{}).get('zipcode')
    result['cuisine'] = []
    result['Restaurant_Menu'] = []
    for cuisine in cuisines:
        result['cuisine'].append(cuisine)
    menu = json_data.get('page_data',{}).get('order',{}).get('menuList',{}).get('menus',{})
    for menus in menu:
        menu_details = {}
        menu_details['menu_name'] = menus.get('menu',{}).get('name')
        menu_details['menu_ID'] = menus.get('menu',{}).get('id')
        menu_details['category'] = []
        category_path = menus.get('menu',{}).get('categories',[])
        
        for category in category_path:
            categories = {}
            categories['category_name'] = category.get('category',{}).get('name')
            categories['category_ID'] = category.get('category',{}).get('id')
            categories['Items'] = []

            for items in category.get('category',{}).get('items',[]):
                items_information = {}
                items_information['item_details'] = items.get('item',{})
                categories['Items'].append(items_information)
            menu_details['category'].append(categories)
        result['Restaurant_Menu'].append(menu_details)
        
        
    return result


def main():
    create(table_name=TABLE_NAME)
    raw = read_normal_files(base_path)
    for raws in raw:
        result = extract_data(raws)
        insert_into_db(TABLE_NAME,result)
        
    
        
    

if __name__ == '__main__':
    main()

    
