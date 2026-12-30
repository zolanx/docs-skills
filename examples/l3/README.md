# l3

状态为生效。

## 用途与使用者

行数统计工具供编辑检查文本规模。

## 从安装到第一次成功的命令

在根目录执行 `python -c "from pathlib import Path; print(len(Path('README.md').read_text(encoding='utf8').splitlines()))"`。

## 预期输出与故障排查

输出正整数。文件找不到时检查当前目录。

[项目文档](docs/README.md)
