/* app.js — UI minimale : appelle l'API, affiche avec textContent, zéro logique métier. */
"use strict";

async function envoyer(requete) {
  const reponse = document.getElementById("reponse");
  const rsn = document.getElementById("rsn");
  const trace = document.getElementById("trace");
  reponse.textContent = "…";
  rsn.textContent = "";
  trace.textContent = "";
  try {
    const r = await fetch("/api/v1/commande", {
      method: "POST",
      headers: (() => {
        const h = {"Content-Type": "application/json"};
        const j = document.getElementById("jeton");
        if (j && j.value) h["Authorization"] = "Bearer " + j.value;
        return h;
      })(),
      body: JSON.stringify(requete),
    });
    const data = await r.json();
    reponse.textContent = JSON.stringify(data, null, 2);
    rsn.textContent = data.rsn ? JSON.stringify(data.rsn, null, 2) : "";
    trace.textContent = data.trace ? JSON.stringify(data.trace, null, 2) : "";
  } catch (err) {
    reponse.textContent = "Erreur réseau : " + String(err);
  }
}

function requeteDepuisTextarea() {
  const texte = document.getElementById("requete").value;
  return JSON.parse(texte);
}

document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("envoyer").addEventListener("click", () => {
    try {
      envoyer(requeteDepuisTextarea());
    } catch (err) {
      document.getElementById("reponse").textContent = "JSON invalide : " + String(err);
    }
  });
  document.getElementById("exemple-format").addEventListener("click", () => {
    document.getElementById("requete").value = JSON.stringify({
      schema: "drave.commande", version: 1, commande: "format.lire",
      params: {surface: "<html><body><h1>Titre</h1><p>Le chat dort.</p></body></html>", format: "html"}
    }, null, 1);
  });
  document.getElementById("exemple-action").addEventListener("click", () => {
    document.getElementById("requete").value = JSON.stringify({
      schema: "drave.commande", version: 1, commande: "action.interpreter",
      params: {surface: "jouer case:4", format: "commande-console"}
    }, null, 1);
  });
  document.getElementById("exemple-morpion").addEventListener("click", () => {
    document.getElementById("requete").value = JSON.stringify({
      schema: "drave.commande", version: 1, commande: "morpion.lire",
      params: {surface: "XOX/.../..."}
    }, null, 1);
  });
  document.getElementById("exemple-maths").addEventListener("click", () => {
    document.getElementById("requete").value = JSON.stringify({
      schema: "drave.commande", version: 1, commande: "maths.calculer",
      params: {formule: "\\frac{1}{3}+\\frac{1}{6}"}
    }, null, 1);
  });
  document.getElementById("exemple-traduction").addEventListener("click", () => {
    document.getElementById("requete").value = JSON.stringify({
      schema: "drave.commande", version: 1, commande: "traduire",
      params: {texte: "Le chat dort.", de: "fr", vers: "en", mode: "natif"}
    }, null, 1);
  });
});
