# Rampa 简体中文版

这是 [lordon1a/rampa](https://github.com/lordon1a/rampa)（larp 等 GTA VI PC 移植版的启动器）的简体中文汉化分支。

**只换语言层，不动启动逻辑。** 上游本身自带完整 i18n 机制（`.po` 语言包 + `t!` 宏 + Slint `@tr`），
所以汉化就是加一个 `zh_CN` 语言包并在语言列表里注册它，其余代码与上游保持一致。

- 语言包：`dil/zh_CN/LC_MESSAGES/rampa.po`，1,435 条文案全部译为简体中文
- 数据层：`src/zh.rs`，把**不经过 `.po` 的表内文案**（118 个设置项的名称与说明、9 个分组、
  取值标签、15 组启动选项、5 个画质预设、26 条模组介绍与提示、按键绑定名）换成中文。
  只在 zh_CN 下生效，查不到就原样返回，不会影响其它语言
- 语言注册：`src/dil.rs`（新增 `ZhCn`）、`dil_makro/lib.rs`（`("zh_CN", "ZhCn")`）
- 不改：`ui/`、`src/` 里任何与功能相关的逻辑、资源、图标

## 下载

见 [Releases](../../releases)：`Rampa-zh-v<版本>.zip`，解压后只有一个 `rampa.exe`，双击即用，无需安装。

## 切换语言

首次打开会跟随 Windows 界面语言：系统是中文就直接是简体中文；否则请点右上角齿轮 →
「语言」→「简体中文」。选择会写进 `rampa.ini`，下次自动沿用。

## 构建

```powershell
# 完整体验（游戏内键盘按键图标 + xinput1_4 模组加载器）需要 larp 源码放在仓库同级：
git clone --depth 1 https://github.com/larpcity/larp.git ..\larp-src
cargo build --release --bin rampa
```

`build.rs` 会从 `..\larp-src\crates\larp-core` 编译 `rampa_tuslar.dll` 并把它整个嵌进 exe；没有
`larp-src` 也能编译，但会静默降级成不带按键图标/模组加载器的版本。产物：`target/release/rampa.exe`。

仓库自带 `.github/workflows/derle.yml`：推送 `v*` 标签会自动拉 larp 源码 → 校验语言包 →
release 编译 → 打包 zip → 发 Release。

中文界面用系统字体回退渲染（Slint 走 fontdb，会自动落到微软雅黑）；若某处出现方框，请反馈。

## 跟随上游

```powershell
.\一键同步上游.ps1
```

会拉取上游 `main`、合并、重建语言包骨架（已有译文保留）、编译，并打印还缺多少条待译。

## 关于许可

**上游 `lordon1a/rampa` 没有 LICENSE 文件**，按默认即「保留所有权利」。本仓库因此以 fork 方式存在，
仅做语言层改动，不主张对上游代码的任何权利，也不移除任何原作者署名。若上游后续补上许可证，
以该许可证为准；若原作者要求下架，本仓库会配合移除。

游戏文件、larp 本体、各模组都不在本仓库内，仍从各自官方 GitHub 发布下载并校验。