#Sur cette page, nous allons créer un générateur de mot de passe sécurisé
#On va commencer par définir la fonction qui générera le mdp
import random
import string
import tkinter
from tkinter import ttk

password_chars = [""]
global use_mode_verif
use_mode_verif = bool(False)

#fonction permettant de générer un mot de passe
#A compléter avec des paramètre gérable depuis l'interface
def gene(length):
    password_chars = ["", random.choice(string.ascii_uppercase), random.choice(string.ascii_lowercase), random.choice(string.digits), random.choice(string.punctuation)]
    while len(password_chars) < length:
        password_chars.append(random.choice(string.digits and string.hexdigits.lower()))
    random.shuffle(password_chars)
    return ''.join(password_chars)

#déclaration de l'interface graphique et de son titre
interface = tkinter.Tk()
interface.title("Super générateur de mot de passe !")
interface.geometry("720x480")
interface.resizable(width=False, height=False)
interface.configure(bg="light blue")
Titre = tkinter.Label(interface, fg="black", bg="light blue", text="générateur de mot de passe sécurisé")
Titre.place(relx=0.5, rely=0.3, anchor="center",)


#déclaration des composants de l'interface génération
choix = [4, 6, 8, 10, 12, 15, 20, 25]
Sortie = ttk.Combobox(interface, textvariable=choix, values=choix, state="readonly", height=12, width=3)
Sortie.set(4)
Sortie.place(relx=0.4, rely=0.5, anchor="center")
entry_resultat = tkinter.Entry(interface)
label_resultat = tkinter.Label(interface)


def buttgene():
    mdp_length = int(Sortie.get())
    mdp = gene(mdp_length)
    entry_resultat.delete(0, tkinter.END)
    label_resultat.configure(fg="black", bg="red",  text='Votre mot de passe généré automatiquement est : "'+mdp+'"')
    label_resultat.place(relx=0.5, rely=0.6, anchor="center",)
    entry_resultat.insert(0, mdp)
    entry_resultat.place(relx=0.5, rely=0.65, anchor="center")
Bouton = tkinter.Button(interface, bg="grey", fg="white", text="générer le mot de passe", command=buttgene)
Bouton.place(relx=0.55, rely=0.5, anchor="center")

#Les composants du mode vérification :
entry_mdp = tkinter.Entry(interface)
out_rate_mdp = tkinter.Label(fg="black", bg="light blue")
def btn_verify():
    verify = entry_mdp.get()
    mdp_len_rate = len(verify)
    mdp_div_rate = int(0)

    if mdp_len_rate < 20 :
        mdp_len_rate = mdp_len_rate
    else :
        mdp_len_rate = 20
    if any(c.isdigit() for c in verify) : mdp_div_rate += int(5)
    if any(c.isupper() for c in verify) : mdp_div_rate += int(5)
    if any(c.islower() for c in verify) : mdp_div_rate +=int(5)
    if any(string.punctuation for c in verify) : mdp_div_rate +=int(5)
    mdp_rate = (int(mdp_len_rate*2) + int(mdp_div_rate))/3
    print(mdp_div_rate, mdp_len_rate, mdp_rate)
    out_rate_mdp.configure(text='La sécurité de votre mot de passe est de  "' + str(mdp_rate) + '/20"')
    out_rate_mdp.place(relx=0.5, rely=0.6, anchor="center", )

btn_verifier = tkinter.Button(interface, bg="grey", fg="white", text="Vérifier le mot de passe", command=btn_verify)
def btn_changemod():
    global use_mode_verif
    if not use_mode_verif:
        use_mode_verif = True
        Bouton.place_forget()
        Sortie.place_forget()
        Btn_change_mod.configure(text="Passer au mode génération")
        entry_mdp.place(relx=0.5, rely=0.5, anchor="center")
        btn_verifier.place(relx=0.5, rely=0.56, anchor="center")

        entry_resultat.place_forget()
        label_resultat.place_forget()
    else:
        use_mode_verif = False
        Btn_change_mod.configure(text="Passer au mode vérification")
        Bouton.place(relx=0.55, rely=0.5, anchor="center")
        Sortie.place(relx=0.4, rely=0.5, anchor="center")

        entry_mdp.place_forget()
        btn_verifier.place_forget()
        out_rate_mdp.place_forget()

Btn_change_mod = tkinter.Button(interface, bg="grey", fg="white", text="Passer au mode vérification", command=btn_changemod)
Btn_change_mod.place(relx=0.5, rely=0.35, anchor="center")



if __name__ == '__main__':
  interface.mainloop()
