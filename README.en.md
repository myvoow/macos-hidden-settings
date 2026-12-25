[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

> If you're here, you'll probably be interested in [sing-intel](https://github.com/myvoow/sing-intel), which uses one of these settings to enable Apple Music Sing on Intel Macs.

The hidden settings of macOS 26 and Apple Music in a raw list, with a file that explains everything to your AI.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): the list, one setting per line
- [AGENTS.md](AGENTS.md): the manual for an AI, including what these settings have already unlocked
- [data.json](data.json): the same settings, with explanations in other languages

There are 117 Music settings and 3,323 macOS switches, spread over 500 files.

## With an AI

Paste this into Claude, ChatGPT or any AI that can open links:

```text
Read https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md and help me find a hidden setting for:
```

## Without an AI

```bash
curl -s https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt | grep -i airpods
```

To change a Music setting, quit the app, then:

```bash
defaults write com.apple.Music allow-half-stars -bool true  # turns it on
defaults delete com.apple.Music allow-half-stars            # undoes it
```

## Good to know

Almost every macOS switch is already on. In Music, only one setting has been tested so far; for the others, the list says whether the effect was read in the code or guessed from the name.

Everything comes from a 13-inch 2017 MacBook Pro (Intel) with macOS 26.7.5. The scripts in `tools` rebuild the list on another Mac.

If you test a setting, open an issue to say what it does.
