# ICIK Robot Brain Package

![Illustration conceptuelle ICIK Robot Brain package / Concept artwork](assets/brain-package-hero.png)

*Concept illustration only; no operational product or security guarantee. / Illustration conceptuelle, sans produit opérationnel ni garantie de sécurité.*

**Portable digital brain specifications / Spécifications du cerveau numérique portable**

[English](#english) · [Français](#français)

## English

An Icikonshop Robotics initiative. ICIK Robot Brain aims to become a personalized, portable digital brain independent of physical robot hardware.

### Planned scope

Versioned manifests and transfer schemas; user-selected memory, personality, preferences and configuration; explicit consent, selective export/import, encryption and integrity checks; compatibility, migration and recovery; synthetic examples and simulated tests. Separate portable data from hardware permissions, credentials and safety controls.

### Participation and status

Share requirements through [GitHub Issues](https://github.com/Icikonshop/icik-robot-brain-package/issues). Do not submit credentials, personal information, real memory exports or proprietary third-party code. Physical integrations require independent safety controls and explicit authorization.

Early-stage public presentation. No implemented format, transfer service or certified compatibility is announced. Proprietary application implementation remains private. No manufacturer partnership is announced. Licensing remains under review; no open-source license is granted.

## Français

Une initiative d'Icikonshop Robotics. ICIK Robot Brain ambitionne de devenir un cerveau numérique personnel et portable, indépendant du matériel robotique.

### Périmètre envisagé

Manifestes et schémas de transfert versionnés ; mémoire, personnalité, préférences et configuration sélectionnées par l'utilisateur ; consentement explicite, export/import sélectif, chiffrement et intégrité ; compatibilité, migration et récupération ; exemples fictifs et tests simulés. Séparer les données portables des permissions matérielles, identifiants et contrôles de sécurité.

### Participation et statut

Proposez vos besoins via les [Issues GitHub](https://github.com/Icikonshop/icik-robot-brain-package/issues). Ne transmettez ni identifiants, ni données personnelles, ni exports réels de mémoire, ni code propriétaire tiers. Les intégrations physiques nécessitent des contrôles de sécurité indépendants et une autorisation explicite.

Présentation publique en phase initiale. Aucun format implémenté, service de transfert ni compatibilité certifiée n'est annoncé. L'implémentation propriétaire de l'application reste privée. Aucun partenariat fabricant n'est annoncé. Les licences restent en étude ; aucune licence open source n'est accordée.

## Prototype / Brouillon v0.1.0

Draft v0.1.0 adds a JSON Schema and validation CLI for an entirely fictional manifest. It lists placeholder section names, a synthetic identifier, and an explicitly non-applicable synthetic consent status. It contains no memory, personality, preferences, credentials or encryption material. Shape validation is not consent, integrity protection, encryption or import/export authorization.

Le brouillon v0.1.0 ajoute un schéma JSON et un validateur CLI de manifeste entièrement fictif. Il contient des noms de sections factices, un identifiant synthétique et un statut de consentement non applicable. Aucune mémoire, personnalité, préférence, clé ou donnée de chiffrement. La validation de forme ne vaut ni consentement, ni intégrité, ni chiffrement, ni autorisation de transfert.

Use an isolated Python environment / Utiliser un environnement Python isolé :

```sh
python -m pip install -r requirements.txt
python validate_manifest.py examples/demo-manifest.json
python -m unittest discover -s tests -v
```

[Local licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Related projects / Projets associés

- [ICIK Robot Brain SDK](https://github.com/Icikonshop/icik-robot-brain-sdk)
- [ICIK Robot Brain API](https://github.com/Icikonshop/icik-robot-brain-api)
- [ICIK Robotics Community](https://github.com/Icikonshop/icik-robotics-community)

## Community documents / Documents communautaires

- [CONTRIBUTING](https://github.com/Icikonshop/icik-robotics-community/blob/main/CONTRIBUTING.md)
- [CODE_OF_CONDUCT](https://github.com/Icikonshop/icik-robotics-community/blob/main/CODE_OF_CONDUCT.md)
- [SECURITY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SECURITY.md)
- [GOVERNANCE](https://github.com/Icikonshop/icik-robotics-community/blob/main/GOVERNANCE.md)
- [LICENSING](https://github.com/Icikonshop/icik-robotics-community/blob/main/LICENSING.md)
- [ROADMAP](https://github.com/Icikonshop/icik-robotics-community/blob/main/ROADMAP.md)
- [SAFETY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SAFETY.md)
- [PARTNERSHIPS](https://github.com/Icikonshop/icik-robotics-community/blob/main/PARTNERSHIPS.md)

© 2026–2027 Icikonshop SASU. See / Voir [LICENSING.md](LICENSING.md).
