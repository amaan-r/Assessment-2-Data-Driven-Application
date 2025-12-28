import requests
import customtkinter as ctk
from PIL import Image
import io
import random

url_drink_name = "https://www.thecocktaildb.com/api/json/v1/1/search.php?s="
url_drink_id = "https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i="
url_ingredient_name = "https://www.thecocktaildb.com/api/json/v1/1/search.php?i="
url_ingredient_id = "https://www.thecocktaildb.com/api/json/v1/1/lookup.php?iid="

def drink_name_input (drink_name):
    url1=f"{url_drink_name}{drink_name}"
    response = requests.get(url1)
    return response.json()

def drink_id_input (drink_id):
    url2=f"{url_drink_id}{drink_id}"
    response = requests.get(url2)
    return response.json()

def ingredient_name_input (ingredient_name):
    url3=f"{url_ingredient_name}{ingredient_name}"
    response = requests.get(url3)
    return response.json()

def ingredient_id_input (ingredient_id):
    url4=f"{url_ingredient_id}{ingredient_id}"
    response = requests.get(url4)
    return response.json()
    
def search_drink():
    error_label.configure(text="")
    image_label.configure(image="")
    name_label.configure(text="")
    instructions_label.configure(text="")
    drink_name = user_input.get()
    if not drink_name.strip():
        error_label.configure(text="Please enter a name or ID")
        return
    if drink_name.strip().isdigit():
        info = drink_id_input(drink_name)
        if not info or not info.get("drinks"):
            info =  ingredient_id_input(drink_name)
    else:
        info = drink_name_input(drink_name)

        if not info or not info.get("drinks"):
            info =  ingredient_name_input(drink_name)

    if info and info.get('drinks'): #drinks
        initial_search_result = info['drinks'][0]
        name_label.configure(text = initial_search_result["strDrink"])
        instructions_label.configure(text=f"Instructions: \n {initial_search_result.get('strInstructions')}")

        image_url = initial_search_result.get("strDrinkThumb")
        if image_url:
            image_data = requests.get(image_url).content
            pillow = Image.open(io.BytesIO(image_data))
            ctk_image = ctk.CTkImage(light_image=pillow, dark_image=pillow, size=(200,200))
            image_label.configure(image=ctk_image)
            image_label.image = ctk_image
        return
    
    if info and info.get('ingredients'): #ingredients
        initial_search_result = info['ingredients'][0]
        name_label.configure(text=initial_search_result["strIngredient"])
        instructions_label.configure(text=f"Details: \n {initial_search_result.get('strDescription')}")
        image_url = f"https://www.thecocktaildb.com/images/ingredients/{initial_search_result['strIngredient']}.png"
        try:
            image_data = requests.get(image_url).content
            pillow = Image.open(io.BytesIO(image_data))
            ctk_image = ctk.CTkImage(light_image=pillow, dark_image=pillow, size = (200,200))
            image_label.configure(image=ctk_image)
            image_label.image = ctk_image
        except:
            pass
        return
    error_label.configure(text="Sorry, no drink or ingredient found.")

def random_drink():
    response = requests.get("https://www.thecocktaildb.com/api/json/v1/1/random.php")
    drink2 = response.json()
    drink = drink2['drinks'][0]
    random_drink_label.configure(text=drink['strDrink'])
    img_data = requests.get(drink['strDrinkThumb']).content
    pil_image = Image.open(io.BytesIO(img_data))
    ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size =(250,250))
    random_image_label.configure(image=ctk_image)
    random_image_label.image = ctk_image
    
def drink_list():
    character = drink_entry.get().lower()
    if len(character) != 1:
        drink_list_label.configure(text="Please enter a valid single character!")
        return
    try:
        count = int(drink_count.get())
        if count < 1:
            drink_list_label.configure(text='Please enter a number greater than 0')
            return
    except ValueError:
        drink_list_label.configure(text='Please enter a valid number')
        return
    response =requests.get(f"https://www.thecocktaildb.com/api/json/v1/1/search.php?f={character}")
    list_parse = response.json()
    drinks = list_parse['drinks']
    if drinks is None:
        drink_list_label.configure(text=f"No drinks found starting with {character}")
        return
    random.shuffle(drinks)
    data = drinks[:min(count, len(drinks))]
    output = ""
    for l in data:
        output += f"{l['strDrink']}\n"
    drink_list_label.configure(text=output)


root = ctk.CTk()
root.geometry('550x650+600+100')
root.title('Cocktail Wiki')
ctk.set_appearance_mode('system')
notebook = ctk.CTkTabview(root, segmented_button_unselected_hover_color="#9e3d13", segmented_button_selected_color='#dd571c')
notebook.pack(pady = 10,padx=10,expand = True, fill ='both')

tab1 = notebook.add("Search a drink or ingredient")
heading_label = ctk.CTkLabel(tab1, text= "Search a drink by typing its name or ID", font = ('Arial',18, 'bold'))
heading_label.pack(pady=10)
user_input =ctk.CTkEntry(tab1, width=300,placeholder_text="Margarita or 11007", font =('Arial' ,18), fg_color='white', text_color='black')
user_input.pack(pady=15)
search_drink_button = ctk.CTkButton(tab1, command = search_drink, width = 250, text = "Search", font=('Arial', 24), fg_color='#dd571c', hover_color="#9e3d13")
search_drink_button.pack(pady=15)
image_label = ctk.CTkLabel(tab1, text='')
image_label.pack(pady=10)
name_label = ctk.CTkLabel(tab1, font =('Arial', 14, 'bold'), text ='')
name_label.pack(pady=10)
instructions_frame = ctk.CTkScrollableFrame(tab1, width =450, height = 150)
instructions_frame.pack(pady=5)
instructions_label = ctk.CTkLabel(instructions_frame, font =('Arial', 14),text='', wraplength=420)
instructions_label.pack()
error_label = ctk.CTkLabel(tab1, font =("Arial", 15, 'bold'),text='')
error_label.pack()

tab2 = notebook.add('Get a random drink')
random_image_label = ctk.CTkLabel(tab2, text="")
random_image_label.pack(pady=30)
random_drink_label = ctk.CTkLabel(tab2, font=("Arial", 20), text ="")
random_drink_label.pack(pady=10)
button = ctk.CTkButton(tab2, text="Get A Random Drink", command=random_drink,width = 250, font=("Arial", 20), fg_color='#dd571c', hover_color="#9e3d13")
button.pack(pady=30)


tab3 = notebook.add("Get a list of drinks")
heading_label = ctk.CTkLabel(tab3, text= "Type any alphabet to get a list", font = ('Arial',24, 'bold'))
heading_label.pack(pady=15)
drink_entry =ctk.CTkEntry(tab3, width=50,justify = 'center', font =('Arial' ,18), fg_color='white', text_color='black')
drink_entry.pack(pady=10)
count_label = ctk.CTkLabel(tab3, text="Number of drinks in the list", font=('Arial',18))
count_label.pack(pady=5)
drink_count = ctk.CTkEntry(tab3, width = 100, placeholder_text = '10', justify = 'center', font =('Arial',18), fg_color='white', text_color='black')
drink_count.pack(pady=10)
scrollable_frame = ctk.CTkScrollableFrame(tab3, width = 450, height = 250)
scrollable_frame.pack()
drink_list_label = ctk.CTkLabel(scrollable_frame, font = ('Arial', 18, 'bold'), text='')
drink_list_label.pack(pady=5)
get_list_button = ctk.CTkButton(tab3, text="Load Drink List", command=drink_list, font=("Arial", 24), width = 200, fg_color='#dd571c', hover_color="#9e3d13")
get_list_button.pack(pady=10)


root.mainloop()
