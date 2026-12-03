# Spotfire C# Application API 文档（Spotfire.Dxp.*）— Spotfire 10.10.3（10.x 唯一在线版本化文档）

从 TIBCO 官方文档站抓取镜像的 **Spotfire 10.10 API Reference**（10.10 为 10.x 系列 LTS，是官网在线保留的唯一 10.x 版本化 API 文档）。

- **来源**: https://docs.tibco.com/pub/doc_remote/sfire-analyst/10.10.3/doc/api/TIB_sfire-analyst_api/Index.aspx
- **抓取日期**: 2026-12-03
- **规模**: 7870 个主题页面 / 53 个命名空间 / 1390 个类型

## 关于 Spotfire 10.0

官网在线**没有** 10.0–10.9、10.11 的版本化 API 文档（已逐一验证，均只返回门户壳页面）。如需 10.0 的 API 参考：

1. **使用本文档替代**：Spotfire.Dxp.* API 高度稳定，且每个成员页均含 "Version Information — Supported in: 10.10, 10.9, ..., 10.1, 10.0, 7.14" 标注，可直接判断某 API 在 10.0 中是否可用（在 md 中搜索 "Supported in"）。
2. **官方 CHM 离线包**：10.0 的原版 API Reference（CHM）随 Spotfire 10.0 SDK 发布，可从 TIBCO eDelivery 下载（需登录账号）：
   https://edelivery.tibco.com/storefront/eval/tibco-spotfire-c1140 登录后选择 Spotfire 10.0.0 的 Developer/SDK 安装包。**GitHub 上无公开 CHM 镜像**（已检索确认）。

## 目录结构

```
Index.html      <- 浏览器打开此文件，左侧 TOC 树形导航，右侧正文（需本地文件浏览）
html/           <- 全部主题页原始 HTML（N_* 命名空间页、T_* 类型页、成员页）
md/             <- 全部主题页对应的 Markdown 版本
md/README.md    <- 命名空间 -> 类型 导航索引（Markdown 阅读入口）
styles/ scripts/ icons/  <- 页面静态资源（保证 HTML 离线可用）
```

## 使用方式

- **浏览 HTML**: 直接打开 `Index.html`，或直接打开 `html/T_Spotfire_Dxp_Application_AnalysisApplication.htm` 等具体页面。
- **阅读/检索 Markdown**: 从 `md/README.md` 索引进入；所有 md 内部链接均为相对路径 `.md` 链接。

## 说明

- md 由 HTML 正文区（Sandcastle `OH_outerContent`）自动转换生成，代码示例保留为 C# 代码块。
- 其他版本镜像：15.1 见 `../spotfire/`，11.4.4 见 `../spotfire-11.4/`。
