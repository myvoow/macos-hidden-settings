[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

Скрытые настройки macOS 26, её приложений и Apple Music простым текстовым списком и файл, который всё объяснит твоему ИИ.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): список на английском, по одной настройке в строке
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt) и [names.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/names.txt): другие имена, найденные в коде, без описаний (10 799)
- [AGENTS.md](AGENTS.md): инструкция для ИИ, а заодно и то, что эти настройки уже помогли включить
- [data.json](data.json): те же настройки, для macOS есть описания на русском

Настроек с описанием в списке: 6872. Из них macOS и её приложения (Finder, Dock, Stage Manager, Safari, Фото, FaceTime, Почта и другие): 5514, Музыка: 117, переменные для Терминала: 352, значения ядра: 292, параметры JavaScript: 404, параметры команд и системных файлов (питание, сетевой доступ, запуск): 193. Там же указано состояние 3323 переключателей macOS, а для 1205 из них по названию описано, что они делают.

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

В небольших тестовых программах проверено настроек: 79, а в Музыке только одна. Для остальных в списке указано, описывает ли их сама Apple внутри macOS, давно ли они известны или эффект угадан по названию и коду. Угадан эффект у 5358, поэтому пробуй их по одной и держи под рукой команду отмены. Почти все переключатели macOS уже включены.

Всё собрано на 13-дюймовом MacBook Pro 2017 года (Intel) с macOS 26.7.5. Скрипты из папки `tools` соберут список на другом Mac.

Если проверишь какую-нибудь настройку, открой issue и напиши, что она делает.
