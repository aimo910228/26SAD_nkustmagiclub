# 作業四　高科大魔術社網站系統設計

第 10 週（11/8–11/14）完成一張類別圖與三組循序圖、活動圖。12/10 幹部頁改版後，安排 12/11–12/21 核對既有設計。

[需求分析](hw3.md) · [專題首頁](README.md)

第一版的設計重點是晚會資訊與報名入口，沿用既有日期歸檔功能。晚會後的維護以幹部頁為例，先將照片上傳至 images/team/，再更新 TEAM.md 的姓名、系所、替代文字和路徑，提交後檢查 GitHub Pages 與正式頁面。

## 類別圖

圖中類別與方法表示設計責任。官網實作以 JavaScript 函式 parseContent 解析 Markdown、prepareActivities 分組、renderPage 呈現。社課另讀 CLASS_SCHEDULE.md。

![設計類別](diagrams/png/classes.png)

## UC1　活動查詢與報名

訪客開啟首頁，活動清單可讀。訪客可查看表單，收件結果由外部服務管理。

### 循序圖

![活動查詢與報名循序圖](diagrams/png/uc1-sequence.png)

### 活動圖

![活動查詢與報名活動圖](diagrams/png/uc1-activity.png)

## UC2　活動自動歸檔

訪客載入活動頁，或開啟中的分頁跨日。已結束的連結保留原網址。

### 循序圖

![活動自動歸檔循序圖](diagrams/png/uc2-sequence.png)

### 活動圖

![活動自動歸檔活動圖](diagrams/png/uc2-activity.png)

## UC3　內容更新與發布

有寫入權限的幹部已確認文案和圖片。正式站顯示已核對的內容，GitHub 保留版本紀錄。

### 循序圖

![內容更新與發布循序圖](diagrams/png/uc3-sequence.png)

### 活動圖

![內容更新與發布活動圖](diagrams/png/uc3-activity.png)

[透明 PNG](diagrams/png) · diagrams/source 內的 Mermaid 為舊版紀錄。