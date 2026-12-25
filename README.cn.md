[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

> 如果你来到这里，你可能也会对 [sing-intel](https://github.com/myvoow/sing-intel) 感兴趣：它利用其中一项设置，在 Intel Mac 上启用 Apple Music Sing。

macOS 26 和 Apple Music 的隐藏设置：一份纯文本清单，外加一个写给 AI 看的完整说明。

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt)：清单，每行一项设置（英文）
- [AGENTS.md](AGENTS.md)：给 AI 的使用说明，也记录了这些设置已经解锁的功能
- [data.json](data.json)：同样的设置，macOS 部分附有中文说明

共有 117 项“音乐”设置和 3323 个 macOS 开关，分布在 500 个文件中。

## 配合 AI 使用

把下面这句话粘贴到 Claude、ChatGPT 或其他能打开链接的 AI 中：

```text
请阅读 https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/AGENTS.md ，然后帮我找一个隐藏设置，用来：
```

## 不用 AI

```bash
curl -s https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt | grep -i airpods
```

要修改“音乐”的设置，请先退出“音乐”，然后运行：

```bash
defaults write com.apple.Music allow-half-stars -bool true  # 启用
defaults delete com.apple.Music allow-half-stars            # 撤销
```

## 注意

macOS 的开关几乎都已经是打开状态。“音乐”的设置目前只实测过一项；其余各项，清单里都注明了效果是从代码中读到的，还是根据名称猜的。

所有内容都来自一台 2017 款 13 英寸 MacBook Pro（Intel，macOS 26.7.5）。用 `tools` 文件夹里的脚本，可以在其他 Mac 上重新生成清单。

如果你测试了某项设置，欢迎提 issue 说明它的作用。
