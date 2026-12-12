# 进位制转换演示器

计算机导论课程小组作业 · Git + Markdown + AI 辅助开发实践

## 项目简介

一个基于 Python + Tkinter 的图形化工具，用于演示十进制整数与二进制、十六进制之间的转换过程，并展示每一步取余的计算细节。

## 功能特性

- 十进制 → 二进制 / 十六进制 实时转换
- 展示逐步取余的计算过程，适合教学演示
- 非法输入自动提示，支持负数与大数

## 运行环境

- Python 3.8 及以上
- 仅使用标准库 tkinter，无需安装第三方依赖

```bash
python src/main.py
```

## 项目结构

```
computer-intro/
├── README.md                  项目说明
├── docs/
│   └── requirement.md         需求与设计文档
├── ai_log/
│   └── AI_Prompts_Log.md      AI 提示词记录
├── src/
│   └── main.py                主程序
├── screenshots/               运行截图
└── .gitignore
```

## 组员分工

| 姓名 | 负责模块 |
| ---- | ---- |
| 张孝祥 | 需求文档、界面设计、AI记录整理 |

## 开发过程

1. 编写需求文档，通过 Pull Request 合并入 main
2. 使用 AI 辅助生成界面骨架，人工修正布局与异常处理
3. 实现转换算法，补充逐步演示功能
4. 制造并解决一次合并冲突，验证协作流程

## 协议

本项目仅用于课程学习，MIT License。