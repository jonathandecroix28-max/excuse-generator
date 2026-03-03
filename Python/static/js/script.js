
const bouton = document.querySelector('#btn-excuse');
const texte = document.querySelector('#affichage');

// 2. On écoute le clic
bouton.addEventListener('click', () => {

    // 3. On appelle la route Python que tu as créée
    fetch('/get_excuse')
        .then(response => response.json()) // On transforme la réponse en JSON
        .then(data => {
            // 4. On utilise la clé "excuse" définie dans ton Python (jsonify)
            texte.innerText = data.excuse;
        })
        .catch(error => console.error("Erreur :", error));
});