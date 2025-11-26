import json
import os


class WR_Recipe:
    def __init__(self, nev, hozzavalok, leiras):
        self.nev = nev
        self.hozzavalok = hozzavalok
        self.leiras = leiras

    def to_dict(self):
        return {"nev": self.nev, "hozzavalok": self.hozzavalok, "leiras": self.leiras}


def WR_format_recipe_details(recipe: WR_Recipe):
    if not recipe:
        return "Válassz egy receptet a listából."

    hozzavalok_lista = [h.strip() for h in recipe.hozzavalok.split(',')]
    hozzavalok_str = "\n".join(f"- {h}" for h in hozzavalok_lista)

    return f"--- {recipe.nev.upper()} ---\n\nHOZZÁVALÓK:\n{hozzavalok_str}\n\nLEÍRÁS:\n{recipe.leiras}"


FILE_NAME = "receptek_mentes.json"


def save_recipes_to_file(recipe_list):
    try:
        data_to_save = [recipe.to_dict() for recipe in recipe_list]

        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            json.dump(data_to_save, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Hiba mentés közben: {e}")
        return False


def load_recipes_from_file():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            data_from_file = json.load(f)

            recipe_list = []
            for item in data_from_file:
                recipe = WR_Recipe(item['nev'], item['hozzavalok'], item['leiras'])
                recipe_list.append(recipe)
            return recipe_list
    except Exception as e:
        print(f"Hiba betöltés közben: {e}")
        return []