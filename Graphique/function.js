const STORAGE_KEY = "catalogbooks_collection_v1";

const searchForm = document.getElementById("searchForm");
const bookInput = document.getElementById("bookInput");
const searchBtn = document.getElementById("searchBtn");
const filterInput = document.getElementById("filterInput");
const statusMsg = document.getElementById("statusMsg");
const bookList = document.getElementById("bookList");
const bookCount = document.getElementById("bookCount");
const clearBtn = document.getElementById("clearBtn");

function chargerLivres() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(raw) ? raw : [];
  } catch (e) {
    return [];
  }
}

function sauvegarderLivres(livres) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(livres));
}

function setStatus(message, type = "") {
  statusMsg.textContent = message;
  statusMsg.className = "status-text" + (type ? ` ${type}` : "");
}

function escapeHTML(value) {
  const div = document.createElement("div");
  div.textContent = String(value ?? "");
  return div.innerHTML;
}

function afficherLivres() {
  const livres = chargerLivres();
  const query = filterInput.value.trim().toLowerCase();
  bookCount.textContent = livres.length;

  const filtres = query
    ? livres.filter(
        (l) =>
          String(l.titre).toLowerCase().includes(query) ||
          String(l.auteur).toLowerCase().includes(query)
      )
    : livres;

  bookList.innerHTML = "";

  if (filtres.length === 0) {
    const msg = livres.length === 0
      ? "Aucun livre dans votre bibliothèque pour le moment. Utilisez la barre de recherche en haut."
      : "Aucun livre ne correspond à votre filtre.";
    bookList.innerHTML = `<div class="empty-box">${escapeHTML(msg)}</div>`;
    return;
  }

  filtres.forEach((livre) => {
    const realIndex = livres.findIndex(
      (item) =>
        item.titre === livre.titre &&
        item.auteur === livre.auteur &&
        String(item.annee) === String(livre.annee)
    );

    const row = document.createElement("article");
    row.className = "book-row";

    const coverHTML = livre.coverId
      ? `<img class="book-cover" src="https://covers.openlibrary.org/b/id/${encodeURIComponent(livre.coverId)}-S.jpg" alt="Couverture de ${escapeHTML(livre.titre)}" loading="lazy">`
      : `<div class="book-cover" aria-hidden="true">📘</div>`;

    row.innerHTML = `
      ${coverHTML}
      <div class="book-meta">
        <div class="book-title">${escapeHTML(livre.titre)}</div>
        <div class="book-author">Auteur : ${escapeHTML(livre.auteur)}</div>
        <div class="book-year">Première publication : ${escapeHTML(livre.annee)}</div>
      </div>
    `;

    const removeBtn = document.createElement("button");
    removeBtn.type = "button";
    removeBtn.className = "btn-remove";
    removeBtn.textContent = "Retirer";
    removeBtn.addEventListener("click", () => {
      if (realIndex !== -1) {
        livres.splice(realIndex, 1);
        sauvegarderLivres(livres);
        afficherLivres();
        setStatus(`Livre retiré : « ${livre.titre} ».`, "ok");
      }
    });

    row.appendChild(removeBtn);
    bookList.appendChild(row);
  });
}

async function chercherLivre(titre) {
  const url = `https://openlibrary.org/search.json?title=${encodeURIComponent(titre)}&limit=1&fields=title,author_name,first_publish_year,cover_i`;
  const response = await fetch(url);

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  const data = await response.json();
  if (!data.docs || data.docs.length === 0) {
    return null;
  }

  const doc = data.docs[0];
  const auteur = Array.isArray(doc.author_name) && doc.author_name.length > 0
    ? doc.author_name[0]
    : "Auteur inconnu";

  return {
    titre: doc.title || "Titre inconnu",
    auteur,
    annee: doc.first_publish_year || "?",
    coverId: doc.cover_i || null
  };
}

searchForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const titre = bookInput.value.trim();
  if (!titre) return;

  searchBtn.disabled = true;
  setStatus(`Recherche de « ${titre} » sur Open Library...`);

  try {
    const livre = await chercherLivre(titre);
    if (!livre) {
      setStatus(`Aucun résultat trouvé pour « ${titre} ».`, "err");
      return;
    }

    const livres = chargerLivres();
    const doublon = livres.some(
      (item) =>
        item.titre.toLowerCase() === livre.titre.toLowerCase() &&
        item.auteur.toLowerCase() === livre.auteur.toLowerCase()
    );

    if (doublon) {
      setStatus(`« ${livre.titre} » est déjà enregistré dans votre liste.`, "err");
      return;
    }

    livres.unshift(livre);
    sauvegarderLivres(livres);
    afficherLivres();
    bookInput.value = "";
    setStatus(`Ajouté : « ${livre.titre} » (${livre.auteur}, ${livre.annee}).`, "ok");
  } catch (err) {
    setStatus("Erreur réseau ou serveur Open Library indisponible.", "err");
  } finally {
    searchBtn.disabled = false;
  }
});

filterInput.addEventListener("input", afficherLivres);

clearBtn.addEventListener("click", () => {
  sauvegarderLivres([]);
  afficherLivres();
  setStatus("La bibliothèque a été vidée.", "ok");
});

afficherLivres();