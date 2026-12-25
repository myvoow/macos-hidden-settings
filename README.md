[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

> Si tu es ici, tu seras probablement intéressé par [sing-intel](https://github.com/myvoow/sing-intel), pour activer Apple Music Sing sur Mac Intel grâce à l'un de ces réglages.

Les réglages cachés de macOS 26 et d'Apple Music dans une liste brute, avec un fichier qui explique tout à ton IA.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt) : la liste, un réglage par ligne, en anglais
- [AGENTS.md](AGENTS.md) : le mode d'emploi pour une IA, avec ce que ces réglages ont déjà permis de débloquer
- [data.json](data.json) : les mêmes réglages, avec les explications en français

Il y a 117 réglages de Musique et 3 323 interrupteurs de macOS, rangés dans 500 fichiers.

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

Presque tous les interrupteurs de macOS sont déjà allumés. Côté Musique, un seul réglage est testé pour l'instant ; pour les autres, la liste indique si l'effet a été lu dans le code ou deviné d'après le nom.

Tout vient d'un MacBook Pro 13 pouces 2017 (Intel) avec macOS 26.7.5. Les scripts du dossier `tools` refont la liste sur un autre Mac.

Si tu testes un réglage, ouvre une issue pour dire ce qu'il fait.
