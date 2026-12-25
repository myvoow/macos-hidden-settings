[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

Скрытые настройки macOS 26, её приложений и Apple Music простым текстовым списком и файл, который всё объяснит твоему ИИ.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): список на английском, по одной настройке в строке
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt): ещё 13 044 настроек, найденных в коде, без описаний
- [AGENTS.md](AGENTS.md): инструкция для ИИ, а заодно и то, что эти настройки уже помогли включить
- [data.json](data.json): те же настройки, для macOS есть описания на русском

В списке 326 настроек macOS и её приложений (Finder, Dock, Stage Manager, Safari, Почта и другие), 117 настроек Музыки и 3323 переключателя macOS из 500 файлов.

Например, шесть настроек возвращают тумблеры, всплывающие меню и ползунки, какими они были до Tahoe, а ещё одна убирает значки из меню. Команды есть в [AGENTS.md](AGENTS.md#bring-back-the-controls-from-before-tahoe).

## С ИИ

Вставь это в Claude, ChatGPT или другой ИИ, который умеет открывать ссылки:

```text
Прочитай https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md и помоги найти скрытую настройку, чтобы:
```

## Без ИИ

```bash
curl -s https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt | grep -i airpods
```

Чтобы изменить настройку Музыки, закрой приложение и выполни:

```bash
defaults write com.apple.Music allow-half-stars -bool true  # включает
defaults delete com.apple.Music allow-half-stars            # отменяет
```

## Полезно знать

Из настроек macOS проверена 21, в небольших тестовых программах, а в Музыке только одна. Для остальных в списке указано, давно ли настройка известна, прочитан ли её эффект в коде или угадан по названию. Почти все переключатели macOS уже включены.

Всё собрано на 13-дюймовом MacBook Pro 2017 года (Intel) с macOS 26.7.5. Скрипты из папки `tools` соберут список на другом Mac.

Если проверишь какую-нибудь настройку, открой issue и напиши, что она делает.
