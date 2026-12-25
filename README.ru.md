[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

> Раз ты здесь, тебе, скорее всего, будет интересен и [sing-intel](https://github.com/myvoow/sing-intel): с помощью одной из этих настроек он включает Apple Music Sing на Mac с Intel.

Скрытые настройки macOS 26 и Apple Music простым текстовым списком и файл, который всё объяснит твоему ИИ.

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt): список на английском, по одной настройке в строке
- [AGENTS.md](AGENTS.md): инструкция для ИИ, а заодно и то, что эти настройки уже помогли включить
- [data.json](data.json): те же настройки, для macOS есть описания на русском

Всего здесь 117 настроек Музыки и 3323 переключателя macOS из 500 файлов.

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

Почти все переключатели macOS уже включены. В Музыке пока проверена только одна настройка. Для остальных в списке указано, прочитан ли эффект в коде или угадан по названию.

Всё собрано на 13-дюймовом MacBook Pro 2017 года (Intel) с macOS 26.7.5. Скрипты из папки `tools` соберут список на другом Mac.

Если проверишь какую-нибудь настройку, открой issue и напиши, что она делает.
