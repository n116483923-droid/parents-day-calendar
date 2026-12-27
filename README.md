# 母亲节 · 父亲节日历（2027–2100）· iOS 可订阅

把 `parents-day-calendar` 整个文件夹放到你的 GitHub 公开仓库并开启 GitHub Pages，就能得到一条公开的日历订阅链接：iPhone 自带「日历」一次订阅，自动显示到 **2100 年**，不用每年手动添加。

## 文件说明

| 文件 | 内容 | 日期数 |
| --- | --- | --- |
| `mothers-day.ics` | 母亲节：每年 5 月第二个星期日 | 74（2027–2100） |
| `fathers-day.ics` | 父亲节：每年 6 月第三个星期日 | 74（2027–2100） |
| `parents-days.ics` | 合并版：母亲节 + 父亲节 | 148（2027–2100） |
| `index.html` | 手机端订阅页，点按钮直接跳转「日历」App 订阅 | — |
| `generate.py` | 生成脚本（仅 Python 标准库），可重新生成全部 `.ics` | — |

- 全部为**全天事件**、`TRANSP:TRANSPARENT`（不占用忙碌时间）。
- 2026 年母亲节（5 月 10 日）和父亲节（6 月 21 日）已过，所以从 2027 年开始。
- 日期采用美国及中国常见日期：母亲节 = 5 月第二个星期日，父亲节 = 6 月第三个星期日。

## 三步上线（GitHub Pages）

1. **新建公开仓库**：GitHub 右上角 `+` → New repository → 名称填 `parents-day-calendar` → 选 **Public** → Create repository。
2. **上传本文件夹里的全部文件**到仓库根目录（`index.html`、三个 `.ics`、`README.md`、`generate.py`、`.nojekyll`）。
   - 网页方式：Add file → Upload files → 把文件拖进去 → Commit changes。
   - `.nojekyll` 是空文件，可省略；想加可以用 Add file → Create new file，文件名填 `.nojekyll`。
3. **开启 Pages**：仓库 Settings → Pages → Source 选 **Deploy from a branch** → Branch 选 `main`，目录选 `/ (root)` → Save。等约 1 分钟。

之后你的公开链接就是（把 `<用户名>` 换成你的 GitHub 用户名）：

```
订阅页    https://<用户名>.github.io/parents-day-calendar/
母亲节    https://<用户名>.github.io/parents-day-calendar/mothers-day.ics
父亲节    https://<用户名>.github.io/parents-day-calendar/fathers-day.ics
合并版    https://<用户名>.github.io/parents-day-calendar/parents-days.ics
```

## 用命令行推送（可选）

先在 GitHub 网页建好空仓库 `parents-day-calendar`（Public，不要勾选 README），然后在本文件夹执行：

```bash
git init -b main
git add .
git commit -m "Add Mother's Day & Father's Day calendars 2027-2100"
git remote add origin https://github.com/<用户名>/parents-day-calendar.git
git push -u origin main
```

推送后按上面的第 3 步开启 Pages。

## iPhone 订阅方法

**推荐：从订阅页一键订阅**

1. 用 Safari 打开 `https://<用户名>.github.io/parents-day-calendar/`
2. 点卡片上的「在 iPhone 上订阅」→ 自动跳到「日历」App 的订阅页面 → 点「订阅」
3. 刷新频率选「每天」即可；想同步到 iCloud 其他设备就保持 iCloud 开关打开

**Safari 地址栏直接打开**（把 `https://` 换成 `webcal://`）：

```
webcal://<用户名>.github.io/parents-day-calendar/parents-days.ics
```

**手动添加（不同步 iCloud，仅本机）**：设置 → 日历 → 账户 → 添加账户 → 其他 → 添加已订阅的日历 → 粘贴 `https://…ics` 链接。

> macOS「日历」：文件 → 新建日历订阅 → 粘贴链接。  
> 注意：通过 `webcal://` 订阅才会自动同步到 iCloud，其他 Apple 设备无需重复操作。

## 重新生成 / 改日期规则

```bash
python3 generate.py
```

生成脚本在 `generate.py` 中，只用标准库。要改年份范围改 `START_YEAR` / `END_YEAR`；要换某个地区的日期规则改 `RULES` 里的 `month` 与 `nth`（第几个星期日）。改完重新执行、提交并推送，订阅者会在下次刷新时看到更新（文件内已声明 `REFRESH-INTERVAL: PT24H`）。

## 说明

- 订阅的是只读日历，系统不会同步修改你本地的其他日历。
- 这是静态文件，没有任何后端或定时任务，部署一次之后不需要维护。
- 文件符合 RFC 5545：UTF-8 编码、CRLF 换行、75 字节折行，已验证 2027–2100 共 74 年日期全部落在正确的星期日。
