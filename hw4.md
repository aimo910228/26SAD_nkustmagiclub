# 作業四　高科大魔術社官網系統設計

[專題首頁](README.md) · [作業三：需求與案例](hw3.md)

## UML 類別圖

依官網 app.js 的物件結構建立概念模型。網站實際由 JavaScript 函式解析 Markdown，圖中類別代表資料的組織方式。

![頁面、區塊與連結類別圖](diagrams/png/classes.png)

parseContent 整理頁面、區塊與連結。eventEndDate 解析選填的到期日。prepareActivities 依台灣日期及頁面類型分類，再交由 renderPage 顯示。社課頁不套用活動歸檔規則。

## UC1　查看近期活動

### 循序圖

![UC1 循序圖](diagrams/png/uc1-sequence.png)

### 活動圖

![UC1 活動圖](diagrams/png/uc1-activity.png)

## UC2　查找過往活動

### 循序圖

![UC2 循序圖](diagrams/png/uc2-sequence.png)

### 活動圖

![UC2 活動圖](diagrams/png/uc2-activity.png)

## UC3　查詢社課時間

### 循序圖

![UC3 循序圖](diagrams/png/uc3-sequence.png)

### 活動圖

![UC3 活動圖](diagrams/png/uc3-activity.png)


[查看透明 PNG 圖檔](diagrams/png) · [查看 Mermaid 原始碼](diagrams/source)
