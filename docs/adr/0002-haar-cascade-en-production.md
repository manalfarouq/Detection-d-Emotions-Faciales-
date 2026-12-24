# 2. Haar Cascade pour détecter les visages

**Statut :** acceptée

## Contexte
Le CNN attend un visage recadré de 48 × 48 pixels. Deux détecteurs ont été essayés dans `notebooks/test_model_image.ipynb` : Haar Cascade (OpenCV) et MTCNN.

## Décision
L'API utilise Haar Cascade. Il tient dans un fichier XML de moins de 1 Mo et n'ajoute aucune dépendance à OpenCV.

## Conséquences
- Haar Cascade est conçu pour des visages de face : un visage de profil ou masqué peut être manqué, et l'API répond alors 404.
- Les deux détecteurs n'ont pas été comparés sur un jeu annoté. Ce serait la première mesure à faire avant d'en changer.
