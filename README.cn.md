[Français](README.md) | [English](README.en.md) | [简体中文](README.cn.md) | [Русский](README.ru.md)

# macos-hidden-settings

macOS 26、系统自带 App 和 Apple Music 的隐藏设置：一份纯文本清单，外加一个写给 AI 看的完整说明。

- [list.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/list.txt)：清单，每行一项设置（英文）
- [keys.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/keys.txt) 和 [names.txt](https://raw.githubusercontent.com/myvoow/macos-hidden-settings/main/names.txt)：在代码中找到的另外 6466 个名称，没有说明
- [AGENTS.md](AGENTS.md)：给 AI 的使用说明，也记录了这些设置已经解锁的功能
- [data.json](data.json)：同样的设置，macOS 部分附有中文说明

清单里有 15007 项带说明的设置：11045 项属于 macOS 和自带 App（访达、程序坞、台前调度、Safari、照片、FaceTime、邮件等），117 项属于“音乐”，1130 个终端变量、647 个内核参数、466 个 JavaScript 选项，以及 1602 个命令和系统文件选项（蓝牙、电源、网络共享、启动、驱动程序）。清单还列出了 3323 个 macOS 开关的状态，并根据名称和代码说明了其中 3099 个的作用。其余 224 个作用不明，清单里也注明了。

比如，有六项设置可以恢复 Tahoe 之前的开关、弹出菜单和滑块样式，还有一项可以去掉菜单里的图标。命令都在 [AGENTS.md](AGENTS.md#bring-back-the-controls-from-before-tahoe) 里。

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

其中 111 项用小测试程序或在终端里实测过，“音乐”的设置只实测过一项。其余各项，清单里都注明了是 macOS 内有苹果自己的说明、早已为人所知，还是根据名称和代码猜的。有 13082 项是猜的，所以请一项一项地试，并备好撤销命令。macOS 的开关几乎都已经是打开状态。

所有内容都来自一台 2017 款 13 英寸 MacBook Pro（Intel，macOS 26.7.5）。用 `tools` 文件夹里的脚本，可以在其他 Mac 上重新生成清单。

如果你测试了某项设置，欢迎提 issue 说明它的作用。
