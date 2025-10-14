#!/usr/bin/env python
# -*- coding: utf-8 -*-

# On importe la bibliothèque random
import random


def horse_race(horses_number):
    """
    This function take an int parameter between 12 and 20,
    then it generates a list of size of 'horses_number'.
    We shuffle that list to simulate a random result of a race and ask
    the user what type of result does he want (tiercé, quarté
    or quinté), then it print a formated result accordingly.

    :param horses_number: an integer parameter
    :return: print out a formated result accordingly or an error message.
    """
    # Validation pour que la course comporte entre 12 et 20 participants uniquement
    if 12 <= horses_number <= 20:

        # Une fois la validation passée, on génère une liste race
        race = list( range( 1, horses_number + 1))

        # Puis, on mélange la liste afin de simuler le résultat de la course
        random.shuffle(race)

        # Création d'un dictionnaire labels avec les 3 choix à suivre pour l'utilisateur
        labels = {
                'tiercé': 3,
                'quarté': 4,
                'quinté': 5
                }

        # Boucle infinie pour gérer les très probables erreurs d'input utilisateur
        while True:

            # Nouvel input utilisateur pour demander le type de résultats souhaités
            type_of_result = input('Quel type de résultat souhaitez vous afficher ? tiercé, quarté ou quinté ').strip().lower()

            if type_of_result in labels:

                # On récupère la valeur correspondante à l'input (3,4 ou 5) que l'on met en variable n
                n = labels[type_of_result]

                # Puis, on affichera le résultat
                print(f'\n--------------------RESULTATS----------------------')
                print(f"Arrivée du {type_of_result.capitalize()} dans l'ordre:" , ' - '.join(map(str, race[:n])), '\n')
                print(f'-----------------NOUVELLE COURSE-------------------')
                break
            else:
                print("Désolé, je n'ai pas saisi votre demande!")


def main():
    """
    This is the main function.
    It takes and verify user input in an infinite loop,
    that we can break to quit the program with a 'Q'.
    The goal is to take an input and validate it,
    then call the 'horse_race' function with that input
    in parameter.

    :return: a formated output with the desired format
    selected by the user (tiercé, quarté or quinté)
    """
    # On crée une boucle infinie avec while pour gérer un input utilisateur
    while True:

        user_input = input("Nombre de participants a la course (entre 12 et 20) ou Q pour Quitter:").strip()

        # 1. Si l'input est Q, on affiche un message de fermeture et on ferme le programme.
        if user_input == 'Q':
            print('Vous quittez le programme!')
            break

        # 2. Sinon, on testera si l'input est bien un nombre
        if user_input.isdigit():

            # Une fois la confirmation passée, appel de notre
            # fonction horse_race() avec l'user input en paramètre
            horse_race(int(user_input))

        else:
            # Si l'input n'est pas un chiffre alors, on retournera une erreur et la question
            # sera à nouveau posée à l'utilisateur.
            print('Saisie invalide! Veuillez réessayer.')

if __name__ == '__main__':
    main()