# Résiliation avec impayé — Lola Pedrini (24/08/2026)

> Cas : l'adhérente a fait bloquer son prélèvement SEPA auprès de sa banque
> (opposition ou révocation de mandat). L'échéance n'a pas été encaissée.
> Décision club : résiliation de l'abonnement + traitement comptable de la somme non reçue.
>
> Cette fiche sert aussi de **procédure type** pour tout futur cas identique.
> RGPD : ne consigner ici aucune donnée au-delà du nom et des étapes réalisées
> (pas d'IBAN, pas de coordonnées, pas de montants détaillés).

---

## 1. Constater l'impayé proprement (avant toute résiliation)

- [ ] Fiche membre → **onglet financier** : vérifier l'état de la dernière échéance.
  - Si le prélèvement est parti puis a été rejeté → le rejet apparaît dans
    **Tableau de bord prélèvements** avec son motif (« opposition » ou « mandat révoqué »).
    SlimPay le renseigne automatiquement et la facture passe en dette.
  - Si le blocage est intervenu avant l'envoi du lot → la facture est simplement **en dette**
    sur la fiche, sans rejet formel. Si besoin, saisir le rejet manuellement
    (Actions financières → Rejets) pour tracer le motif.
- [ ] **Signaler un incident de paiement** sur la fiche : trace officielle de l'impayé,
  et peut bloquer automatiquement l'accès au club.
- [ ] Vérifier dans les **scénarios de rejet** qu'aucune re-présentation automatique
  n'est programmée pour cette échéance (inutile de re-prélever un compte en opposition :
  rejet garanti + frais).

## 2. Résilier l'abonnement

- [ ] ⚠️ **Fenêtre J-3** : si un lot de prélèvement doit partir dans les 3 jours ouvrés,
  attendre son passage avant de toucher à l'abonnement (sinon erreurs SlimPay).
- [ ] Fiche membre → onglet **Abonnement** → trois points → **« Résilier l'abonnement »** :
  - Date de réception de la demande : aujourd'hui.
  - Motif : impayé / blocage de prélèvement (résiliation à l'initiative du club).
  - Date effective : selon préavis contractuel, ou immédiate si le contrat prévoit
    une clause résolutoire pour non-paiement.
- [ ] Mode de remboursement : **« Ne pas rembourser »** — rien n'a été encaissé,
  il n'y a rien à rembourser. Cela stoppe aussi les échéances futures.
- [ ] Vérifier l'**échéancier** après validation : plus aucune échéance après la date effective.

## 3. Traiter la somme non reçue (le cœur comptable)

**✅ Décision du 24/08/2026 : Option B — abandon de créance** (pas de recouvrement).

### Option A — Recouvrer la créance — *non retenue*
- [ ] Laisser la facture **en dette** sur la fiche (elle reflète la réalité comptable).
- [ ] Relancer par email/courrier ; si sans réponse : mise en demeure
  (module de recouvrement Resamania si activé).
- Rappel : bloquer un prélèvement **ne vaut pas résiliation** — les sommes dues
  jusqu'à la date effective restent exigibles. Si engagement initial en cours,
  le contrat peut permettre de réclamer le solde.

### Option B — Abandonner la créance (write-off) — **retenue**
- [ ] Fiche → onglet financier → **« Créer un avoir »** du montant exact de la facture impayée.
  Motif à consigner : « Abandon de créance — blocage prélèvement + résiliation ».
- [ ] Sur la facture impayée → **« Utiliser un avoir »** → solder la facture avec cet avoir.
- Effet : la dette disparaît, l'avoir vient **corriger le chiffre d'affaires**
  (le CA Resamania comptabilise les ventes impayées ; l'avoir remet CA et réalité en ligne),
  et la fiche est propre pour l'archivage.
- C'est la **seule méthode conforme NF525** après clôture de caisse :
  l'annulation de facture n'est possible qu'avant clôture, l'avoir marche toujours.

### 🚫 À ne jamais faire
- **Ne jamais saisir un faux paiement** (espèces, virement…) pour « faire disparaître »
  la dette : cela fausse la caisse, le journal NF525 et l'écart CA / encaissé.
- Ne pas supprimer ni modifier la facture après clôture (impossible et illégal — NF525).

## 4. Vérifications finales

- [ ] Tableau de bord : la résiliation apparaît dans « Résiliations reçues » ;
  la cliente passera en « Ancien client » 24 h après la date effective.
- [ ] Si option B : l'avoir apparaît bien dans le journal / l'export comptable
  transmis à l'expert-comptable.
- [ ] Statut de la résiliation passé à « Acceptée » (pas laissé « À arbitrer »).
- [ ] Email de confirmation envoyé à l'adhérente (résiliation + sort de la somme due
  ou de l'abandon de créance).

---

## Suivi du cas

| Date | Action | Fait par |
|---|---|---|
| 24/08/2026 | Blocage du prélèvement constaté, procédure créée | David |
| 24/08/2026 | Décision : abandon de créance (option B) | David |
| | Résiliation saisie dans Resamania | |
| | Avoir créé et utilisé sur la facture impayée | |

> ⚖️ Note : contenu opérationnel, pas un conseil juridique. Pour un vrai contentieux
> de recouvrement, passer par l'expert-comptable ou un avocat.
