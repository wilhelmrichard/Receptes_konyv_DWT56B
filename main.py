import tkinter as tk
from tkinter import scrolledtext, messagebox, Toplevel, Entry, Label, Text
import WR_recipe_logic


class AddRecipeWindow(Toplevel):
    def __init__(self, parent, save_callback):
        super().__init__(parent)
        self.title("Új Recept Felvétele")
        self.geometry("400x400")
        self.transient(parent)
        self.grab_set()

        self.save_callback = save_callback

        Label(self, text="Recept Neve:").pack(pady=(10, 0))
        self.entry_nev = Entry(self, width=50)
        self.entry_nev.pack(padx=10, fill=tk.X)

        Label(self, text="Hozzávalók (vesszővel elválasztva):").pack(pady=(10, 0))
        self.entry_hozzavalok = Entry(self, width=50)
        self.entry_hozzavalok.pack(padx=10, fill=tk.X)

        Label(self, text="Leírás:").pack(pady=(10, 0))
        self.text_leiras = Text(self, height=10, width=50, wrap=tk.WORD)
        self.text_leiras.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        btn_save = tk.Button(self, text="Mentés", command=self.on_save)
        btn_save.pack(pady=10)

    def on_save(self):
        nev = self.entry_nev.get()
        hozzavalok = self.entry_hozzavalok.get()
        leiras = self.text_leiras.get("1.0", tk.END).strip()

        if nev and hozzavalok and leiras:
            new_recipe = WR_recipe_logic.WR_Recipe(nev, hozzavalok, leiras)
            self.save_callback(new_recipe)
            self.destroy()
        else:
            messagebox.showerror("Hiba", "Minden mező kitöltése kötelező!", parent=self)


class RecipeBookApp:
    def __init__(self, root_ablak):
        self.root = root_ablak
        self.root.title("WR Receptkönyv")
        self.root.geometry("700x500")

        self.recipes = []

        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        list_frame = tk.Frame(main_frame)
        list_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        Label(list_frame, text="Receptek").pack()
        self.listbox_recipes = tk.Listbox(list_frame, width=30, exportselection=False)
        self.listbox_recipes.pack(fill=tk.Y, expand=True)
        self.listbox_recipes.bind('<<ListboxSelect>>', self.display_selected_recipe)

        details_frame = tk.Frame(main_frame)
        details_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        Label(details_frame, text="Recept Részletei").pack()
        self.text_details = scrolledtext.ScrolledText(details_frame, wrap=tk.WORD, state='disabled')
        self.text_details.pack(fill=tk.BOTH, expand=True)

        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.btn_load = tk.Button(bottom_frame, text="Betöltés", command=self.load_all_recipes)
        self.btn_load.pack(side=tk.LEFT, padx=5)

        self.btn_save = tk.Button(bottom_frame, text="Mentés", command=self.save_all_recipes)
        self.btn_save.pack(side=tk.LEFT, padx=5)

        self.btn_new = tk.Button(bottom_frame, text="Új Recept", command=self.open_add_recipe_window)
        self.btn_new.pack(side=tk.RIGHT, padx=5)

    def refresh_listbox(self):
        self.listbox_recipes.delete(0, tk.END)
        for recipe in self.recipes:
            self.listbox_recipes.insert(tk.END, recipe.nev)

    def display_selected_recipe(self, event=None):
        selected_indices = self.listbox_recipes.curselection()
        if not selected_indices:
            return

        selected_index = selected_indices[0]
        recipe = self.recipes[selected_index]

        details_text = WR_recipe_logic.WR_format_recipe_details(recipe)

        self.text_details.config(state='normal')
        self.text_details.delete("1.0", tk.END)
        self.text_details.insert("1.0", details_text)
        self.text_details.config(state='disabled')

    def load_all_recipes(self):
        self.recipes = WR_recipe_logic.load_recipes_from_file()
        self.refresh_listbox()
        messagebox.showinfo("Betöltés", f"{len(self.recipes)} recept sikeresen betöltve.")

    def save_all_recipes(self):
        if WR_recipe_logic.save_recipes_to_file(self.recipes):
            messagebox.showinfo("Mentés", "Receptek sikeresen elmentve.")
        else:
            messagebox.showerror("Hiba", "A mentés sikertelen volt.")

    def open_add_recipe_window(self):
        AddRecipeWindow(self.root, self.add_recipe_callback)

    def add_recipe_callback(self, new_recipe):
        self.recipes.append(new_recipe)
        self.refresh_listbox()
        self.listbox_recipes.select_set(tk.END)
        self.display_selected_recipe()


if __name__ == "__main__":
    root = tk.Tk()
    app = RecipeBookApp(root)
    app.load_all_recipes()
    root.mainloop()