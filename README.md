[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

Les réglages cachés de macOS 26, de ses apps et d'Apple Music dans une liste brute, avec un fichier qui explique tout à ton IA.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt) : la liste, un réglage par ligne, en anglais
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt) : 1 703 noms trouvés dans le code qui ressemblent à des réglages mais n'en sont pas, et pourquoi
- [AGENTS.md](AGENTS.md) : le mode d'emploi pour une IA, avec ce que ces réglages ont déjà permis de débloquer
- [data.json](data.json) : les mêmes réglages, avec les explications en français

20 064 réglages y sont expliqués : 14 530 pour macOS et ses apps (Finder, Dock, Stage Manager, Safari, Photos, FaceTime, Mail...), 117 pour Musique, 2 000 variables pour le Terminal, 967 valeurs du noyau, 509 options de JavaScript et 1 941 options de commandes et de fichiers système (Bluetooth, énergie, partage réseau, démarrage, pilotes). La liste donne aussi l'état de 3 323 interrupteurs de macOS et ce que font 3 267 d'entre eux, d'après leur nom et le code. Aucun programme trouvé dans macOS 26.7.1 ne lit les 56 autres, et la liste le dit.

Par exemple, six réglages remettent les interrupteurs, les menus déroulants et les curseurs d'avant Tahoe, et un autre enlève les icônes des menus. Les commandes sont dans [AGENTS.md](AGENTS.md#bring-back-the-controls-from-before-tahoe).

## Avec une IA

Colle ça dans Claude, ChatGPT ou une autre IA qui peut ouvrir des liens :

```text
Lis https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md et aide-moi à trouver un réglage caché pour :
```

Si ton Mac rame ou se remplit, [macos-ai-debloat](https://github.com/myvoow/macos-ai-debloat) aide ton IA à trouver ce qui consomme trop, puis à nettoyer ce que tu choisis.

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

111 réglages sont testés, dans de petits programmes d'essai ou dans le Terminal, et un seul côté Musique. Pour les autres, la liste indique si Apple décrit le réglage dans macOS, s'il est connu depuis longtemps ou si l'effet est deviné d'après le nom et le code. Pour 4 614, le rôle est déduit du code autour du nom, sans essai. 13 415 sont devinés, donc essaie-les un par un et garde la commande d'annulation sous la main. Presque tous les interrupteurs de macOS sont déjà allumés.

La liste vient d'un MacBook Pro 13 pouces 2017 (Intel) avec macOS 26.7.5. Une partie des explications vient du code de macOS 26.7.1, lu sur un Hackintosh. Les scripts du dossier `tools` refont la liste sur un autre Mac.

Si tu testes un réglage, ouvre une issue pour dire ce qu'il fait.
