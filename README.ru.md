[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

Скрытые настройки macOS 26, её приложений и Apple Music простым текстовым списком и файл, который всё объяснит твоему ИИ.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): список на английском, по одной настройке в строке
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt) и [names.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/names.txt): другие имена, найденные в коде, без описаний (6466)
- [AGENTS.md](AGENTS.md): инструкция для ИИ, а заодно и то, что эти настройки уже помогли включить
- [data.json](data.json): те же настройки, для macOS есть описания на русском

Настроек с описанием в списке: 15 007. Из них macOS и её приложения (Finder, Dock, Stage Manager, Safari, Фото, FaceTime, Почта и другие): 11 045, Музыка: 117, переменные для Терминала: 1130, значения ядра: 647, параметры JavaScript: 466, параметры команд и системных файлов (Bluetooth, питание, сетевой доступ, запуск, драйверы): 1602. Там же указано состояние 3323 переключателей macOS, а для 3099 из них по названию и коду описано, что они делают. Назначение остальных (224) неизвестно, и в списке это указано.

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

В небольших тестовых программах и в Терминале проверено настроек: 111, а в Музыке только одна. Для остальных в списке указано, описывает ли их сама Apple внутри macOS, давно ли они известны или эффект угадан по названию и коду. Угадан эффект у 13 082, поэтому пробуй их по одной и держи под рукой команду отмены. Почти все переключатели macOS уже включены.

Всё собрано на 13-дюймовом MacBook Pro 2017 года (Intel) с macOS 26.7.5. Скрипты из папки `tools` соберут список на другом Mac.

Если проверишь какую-нибудь настройку, открой issue и напиши, что она делает.
