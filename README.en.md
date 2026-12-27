[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

The hidden settings of macOS 26, its apps and Apple Music in a raw list, with a file that explains everything to your AI.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): the list, one setting per line
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt): 1,703 names found in the code that look like settings but are not, and why
- [AGENTS.md](AGENTS.md): the manual for an AI, including what these settings have already unlocked
- [data.json](data.json): the same settings, with explanations in other languages

It explains 20,064 settings: 14,530 for macOS and its apps (Finder, Dock, Stage Manager, Safari, Photos, FaceTime, Mail...), 117 for Music, 2,000 variables for the Terminal, 967 kernel values, 509 JavaScript options and 1,941 options of commands and system files (Bluetooth, energy, network sharing, startup, drivers). It also gives the state of 3,323 macOS switches and what 3,267 of them do, going by their names and the code. No program found in macOS 26.7.1 reads the other 56, and the list says so.

For example, six settings bring back the switches, pop-up menus and sliders from before Tahoe, and another one removes the icons from the menus. The commands are in [AGENTS.md](AGENTS.md#bring-back-the-controls-from-before-tahoe).

## With an AI

Paste this into Claude, ChatGPT or any AI that can open links:

```text
Read https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md and help me find a hidden setting for:
```

If your Mac is slow or full, [macos-ai-debloat](https://github.com/myvoow/macos-ai-debloat) helps your AI find what uses too much, then clean what you pick.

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

111 settings have been tested, in small test programs or in the Terminal, and only one in Music. For the others, the list says whether Apple describes the setting inside macOS, whether it has been known for years or whether its effect was guessed from the name and the code. For 4,614, the role was worked out from the code around the name, without a test. 13,415 are guesses, so try them one at a time and keep the undo command at hand. Almost every macOS switch is already on.

The list comes from a 13-inch 2017 MacBook Pro (Intel) with macOS 26.7.5. Some of the explanations come from the code of macOS 26.7.1, read on a Hackintosh. The scripts in `tools` rebuild the list on another Mac.

If you test a setting, open an issue to say what it does.
