# my-cli-tool

一个最小可用的 Python 命令行工具骨架，自带两个子命令，可直接当模板继续扩展。

## 环境要求

- Python 3.8 及以上

## 使用

```bash
# 查看版本
python mycli.py --version

# 打招呼
python mycli.py hello
python mycli.py hello panzi

# 打印当前时间
python mycli.py time
python mycli.py time --iso
```

## 命令一览

| 命令 | 说明 |
| --- | --- |
| `hello [name]` | 打印问候语，不传名字时使用 `world` |
| `time [--iso]` | 打印当前时间，`--iso` 输出 ISO 8601 格式 |

## 目录结构

```
my-cli-tool/
├── mycli.py       # 入口与子命令实现
├── README.md
└── .gitignore
```

## 扩展方式

1. 在 `mycli.py` 中新增 `cmd_xxx(args)` 函数
2. 在 `build_parser()` 里用 `sub.add_parser("xxx", ...)` 注册子命令，并用 `set_defaults(func=cmd_xxx)` 绑定

## 许可

未指定许可证。