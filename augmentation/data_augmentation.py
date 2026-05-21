import os
import imageio
import numpy as np
import imgaug.augmenters as iaa

# percorso cartella dataset di input
percorsoInput = os.path.join(os.getcwd(), "input")

# percorso cartella di output principale
percorsoOutput = os.path.join(os.getcwd(), "output")

# crea cartella output se non esiste
os.makedirs(percorsoOutput, exist_ok=True)


# lista trasformazioni da applicare
trasformazioni = {
    "flip": iaa.Fliplr(1.0),
    "rotate": iaa.Affine(rotate=(-45, 45), cval=255),
    "contrast": iaa.GammaContrast(gamma=(0.5, 2.0)),
    "brightness": iaa.AddToBrightness((-30, 30)),
    "scale": iaa.Affine(scale=(0.5, 1.5), cval=255),
    "perspective": iaa.PerspectiveTransform(scale=(0.01, 0.15), cval=255),
    "translate": iaa.Affine(translate_percent={"x": (-0., 0.2), "y": (-0.2, 0.2)}, cval=255),
    "shearing": iaa.Affine(shear=(-16, 16), cval=255),
    "mix": iaa.Sequential([
        iaa.Fliplr(1.0),
        iaa.Affine(rotate=(-45, 45), cval=255),
        iaa.GammaContrast(gamma=(0.5, 2.0)),
        iaa.AddToBrightness((-30, 30)),
        iaa.Affine(scale=(0.5, 1.5), cval=255),
        iaa.PerspectiveTransform(scale=(0.01, 0.15), cval=255),
        iaa.Affine(translate_percent={"x": (-0., 0.2), "y": (-0.2, 0.2)}, cval=255),
        iaa.Affine(shear=(-16, 16), cval=255)
    ])
}


# funzione per rimuovere bordi neri
# crea maschera booleana: True dove almeno un canale RGB è > tol (quindi non nero)
def rimuoviBordiNeri(immagine, tol=5): # tol -> tolleranza

    maschera = np.any(immagine > tol, axis=-1) # considera ogni canale rgb

    if not np.any(maschera): # se immagine completamente nera la restituisce
        return immagine

    # trova bordi non neri
    coordinate = np.argwhere(maschera)
    y0, x0 = coordinate.min(axis=0)
    y1, x1 = coordinate.max(axis=0) + 1

    #restituisce immagine
    return immagine[y0:y1, x0:x1]

# scansiona ricorsivamente tutte le cartelle
for dirCorrente, _, fileNomi in os.walk(percorsoInput):
    immaginiPresenti = [f for f in fileNomi if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]

    if not immaginiPresenti:
        continue  # salta se non ci sono immagini

    # percorso relativo rispetto alla cartella di input
    percorsoRelativo = os.path.relpath(dirCorrente, percorsoInput)

    # crea cartelle di output per ciascuna trasformazione
    for nomeTrasformazione in trasformazioni:
        dirOutput = os.path.join(percorsoOutput, percorsoRelativo, nomeTrasformazione)
        os.makedirs(dirOutput, exist_ok=True)

    # processa ciascuna immagine
    for nomeFile in immaginiPresenti:
        percorsoImmagine = os.path.join(dirCorrente, nomeFile)
        immagine = imageio.v2.imread(percorsoImmagine)

        if len(immagine.shape) == 3 and immagine.shape[2] == 4:
            immagine = immagine[:, :, :3]  # tiene solo i canali RGB, scarta la trasparenza
        elif len(immagine.shape) == 2:
            immagine = np.stack((immagine,) * 3, axis=-1)  # gestisce eventuali immagini in scala di grigi

        nome, estensione = os.path.splitext(nomeFile)

        # trasformazione per ogni immagine
        for nomeTrasformazione, trasformazione in trasformazioni.items():
            augImmagine = trasformazione(image=immagine)

            # casi in cui è necessario rimuovere i bordi neri
            if nomeTrasformazione in ["scale", "translate", "mix"]:
                augImmagine = rimuoviBordiNeri(augImmagine)

            percorsoOutputImmagine = os.path.join(
                percorsoOutput,
                percorsoRelativo,
                nomeTrasformazione,
                f"{nome}_{nomeTrasformazione}{estensione}"
            )
            imageio.imwrite(percorsoOutputImmagine, augImmagine)