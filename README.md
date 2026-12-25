[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

Les réglages cachés de macOS 26, de ses apps et d'Apple Music dans une liste brute, avec un fichier qui explique tout à ton IA.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt) : la liste, un réglage par ligne, en anglais
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt) : 13 044 autres réglages trouvés dans le code, sans explication
- [AGENTS.md](AGENTS.md) : le mode d'emploi pour une IA, avec ce que ces réglages ont déjà permis de débloquer
- [data.json](data.json) : les mêmes réglages, avec les explications en français

La liste compte 326 réglages de macOS et de ses apps (Finder, Dock, Stage Manager, Safari, Mail...), 117 réglages de Musique et 3 323 interrupteurs de macOS, rangés dans 500 fichiers.

Par exemple, six réglages remettent les interrupteurs, les menus déroulants et les curseurs d'avant Tahoe, et un autre enlève les icônes des menus. Les commandes sont dans [AGENTS.md](AGENTS.md#bring-back-the-controls-from-before-tahoe).

## Avec une IA

Colle ça dans Claude, ChatGPT ou une autre IA qui peut ouvrir des liens :

```text
Lis https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md et aide-moi à trouver un réglage caché pour :
```

## Sans IA

```bash
curl -s https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt | grep -i airpods
```

Pour changer un réglage de Musique, quitte l'app, puis :

```bash
defaults write com.apple.Music allow-half-stars -bool true  # active
defaults delete com.apple.Music allow-half-stars            # annule
```

## À savoir

21 réglages de macOS sont testés, dans de petits programmes d'essai, et un seul côté Musique. Pour les autres, la liste indique si le réglage est connu depuis longtemps, si l'effet a été lu dans le code ou s'il est deviné d'après le nom. Presque tous les interrupteurs de macOS sont déjà allumés.

Tout vient d'un MacBook Pro 13 pouces 2017 (Intel) avec macOS 26.7.5. Les scripts du dossier `tools` refont la liste sur un autre Mac.

Si tu testes un réglage, ouvre une issue pour dire ce qu'il fait.
