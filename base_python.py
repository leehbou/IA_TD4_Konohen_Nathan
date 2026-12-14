import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import 

# Variables
DEFAULT_WIDTH = 500
DEFAULT_HEIGHT = 500
NB_VILLE = 21

# Classe Point pour représenter les villes


class Point:
    def __init__(self, name="", x=0, y=0):
        self.name = name
        self.x = x
        self.y = y

class Data:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Neuron:
    def __init__(self, x, y):
        self.x = x
        self.y = y

NeuronSet = [Neuron(0,0) for _ in range(20)]
DataSet = [Data(0,0) for _ in range(20)]
dataTiree = []
def InitialiseSet(): 
    for data in DataSet:
        data.x = np.random.randint(0, 201)
        data.y = np.random.randint(0, 201)

def SortData():
    i = np.random.randint(len(DataSet))
    data = DataSet[i]
    while(data in dataTiree):
        i = np.random.randint(len(DataSet))
        data = DataSet[i]
    dataTiree.append(data)
    return data

def calculPotentiel(data):
    neuronPotentiel = []
    for neuron in NeuronSet:
        potentiel = np.sqrt( (neuron.x - data.x)**2 + (neuron.y - data.y)**2 )
        neuronPotentiel.append(potentiel)
    return neuronPotentiel
    
def calculActivite(data):
    neuronPotentiel = calculPotentiel(data)
    neuronActivite = []
    i = 0
    for _ in NeuronSet:
        activite = 1/(1 - neuronPotentiel[i])
        neuronActivite.append(activite)
        i += 1
    return neuronActivite
    
def neuronGagnant(data):
    neuronActivite = calculActivite(data)
    maxi = -10000
    indiceNeuron = 0
    for i in range(neuronActivite):
        if(maxi < neuronActivite[i]):
            maxi = neuronActivite[i]
            indiceNeuron = i
    return indiceNeuron
        
    
    
# Liste de Points pour les villes
ville = []

# Fonction pour charger les villes depuis un fichier


def load_cities(filename):
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 3:
                    name = parts[0]
                    x = int(parts[1]) - 5  # Décalage pour ajuster la position
                    y = int(parts[2]) - 5
                    ville.append(Point(name, x, y))
        print("Villes chargées avec succès.")
    except FileNotFoundError:
        print(f"Erreur : le fichier '{filename}' est introuvable.")
    except Exception as e:
        print(f"Erreur lors du chargement des villes : {e}")

# Fonction pour lire une image PPM et retourner les données de l'image


def read_ppm(filename):
    try:
        img = Image.open(filename).convert("RGB")
        return np.array(img)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier PPM {filename} : {e}")
        return None

# Fonction pour afficher l'image avec les points des villes et les lignes


def display_map_with_cities(image_data, cities):
    if image_data is None:
        print("Erreur : les données de l'image sont manquantes.")
        return

    # Définir une taille de figure plus grande (par exemple 12x12 pouces)
    plt.figure(figsize=(12, 12))

    # Affiche l'image
    plt.imshow(image_data)
    plt.axis("off")  # Cache les axes

    # Affiche les points pour chaque ville
    x_coords = [city.x for city in cities]
    y_coords = [city.y for city in cities]

    # Tracer les points (rouges) pour chaque ville
    plt.scatter(x_coords, y_coords, color="red", s=30, label="Villes")

    # Trace les lignes entre les villes dans l'ordre (vertes)
    plt.plot(x_coords, y_coords, color="green",
             linewidth=1, label="Lignes entre villes")

    # Ajoute les noms des villes
    for city in cities:
        plt.text(city.x, city.y, city.name, fontsize=8, ha="right")

    # Affiche la carte
    plt.legend()
    plt.show()


def display_khonen(image_data, cities):
    if image_data is None:
        print("Erreur : les données de l'image sont manquantes.")
        return

    # Définir une taille de figure plus grande (par exemple 12x12 pouces)
    plt.figure(figsize=(12, 12))

    # Affiche l'image
    plt.imshow(image_data)
    plt.axis("off")  # Cache les axes


def InitialiseSet():
    None
# A faire


def SortData():
    None
# A faire

# Fonction principale


def main():
    # Charger les villes et l'image
    load_cities("Villes_et_positions_dans_image.txt")
    img_data = read_ppm("carte_france_vierge.ppm")

    # Affiche la carte avec les villes
    display_map_with_cities(img_data, ville)  # Ceci est un example
    while (1):
        # mettre les fonction de mise a jour ainsi que une fonction d'arret

        # display_khonen()
        None


if __name__ == "__main__":
    main()
