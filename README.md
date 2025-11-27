# 毕业设计项目说明

- **题目：** 基于Flask的温控箱图形化交互平台设计
- **姓名：** 陈多慧
- **学号：** 3122001431
- **届别：** 2026
- **指导老师：** 徐荣华

---

## 一、项目简介

（这里简要描述本课题的背景、意义和应用场景）

---

## 二、仓库结构说明

```text
src/         # 代码（Python / ESP32 / Web / 其他）
docs/        # 论文、开题、中期文档等
refs/        # 参考资料，参考文献
hardware/    # 硬件电路图（如适用）
```



---

## 三、开发环境说明

- 操作系统：Windows / Linux / macOS
- 主要开发语言：Python / C / C++ / …
- 推荐工具：VSCode / PyCharm / PlatformIO / MATLAB 等

（根据实际课题自行补充）

---

## 四、Git 使用规范

1. 每次完成一个小目标再提交：

```bash
git add .
git commit -m "说明本次完成的内容"
git push
```

2. 禁止 `git push --force` 等破坏历史的操作。

3. 关键阶段需要打 tag：

- 开题：`v0.1-proposal`
- 中期：`v0.5-midterm`
- 最终：`v1.0-final`

```bash
git tag v0.5-midterm
git push origin v0.5-midterm
```

---

## 五、周报与问题反馈（Issues）

- 每周使用「周报 / Weekly Report」模板创建 Issue。  

在 Issue 中可以粘贴截图、日志、代码片段等，便于老师指导。

---

## 六、说明

[毕业设计统一注意事项](https://gitee.com/rowaxu/grad-guidelines/blob/master/NOTICE.md)


本项目仓库仅用于教学与毕业设计评审，不公开对外。
