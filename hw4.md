# 作業四　高科大魔術社官網系統設計

[專題首頁](README.md) · [作業三：需求與案例](hw3.md)

## UML 類別圖

依官網 app.js 的物件結構建立概念模型。網站實際由 JavaScript 函式解析 Markdown，圖中類別代表資料的組織方式。

```mermaid
classDiagram
    class Page {
        +String title
        +String subtitle
        +String[] intro
    }
    class Section {
        +String title
        +String[] paragraphs
        +String[] images
    }
    class Link {
        +String label
        +String href
        +String until
    }
    Page "1" *-- "0..*" Section : sections
    Section "1" *-- "0..*" Link : links
```

parseContent 整理頁面、區塊與連結。eventEndDate 解析選填的到期日。prepareActivities 依台灣日期及頁面類型分類，再交由 renderPage 顯示。社課頁不套用活動歸檔規則。

## UC1　查看近期活動

### 循序圖

```mermaid
sequenceDiagram
    actor V as 訪客
    participant B as 瀏覽器
    participant S as 網站主機
    V->>B: 開啟首頁
    B->>S: 讀取 EDIT_CONTENT.md
    alt 內容載入成功
        S-->>B: 回傳 Markdown
        B->>B: 依台灣日期篩選近期活動
        alt 有近期活動嗎？
            B-->>V: 顯示介紹與報名連結
        else 清單為空
            B-->>V: 提示查看過往紀錄
        end
    else 無法讀取
        S-->>B: 回傳錯誤
        B-->>V: 提示稍後重新整理
    end
```

### 活動圖

```mermaid
flowchart TD
    A((開始)) --> B["開啟首頁"]
    B --> C["讀取 EDIT_CONTENT.md"]
    C --> D{"內容載入成功嗎？"}
    D -->|否| E["提示稍後重新整理"]
    D -->|是| F["依台灣日期篩選近期活動"]
    F --> G{"有近期活動嗎？"}
    G -->|是| H["顯示介紹與報名連結"]
    G -->|否| I["提示查看過往紀錄"]
    I --> Z((結束))
    H --> Z((結束))
    E --> Z
```

## UC2　查找過往活動

### 循序圖

```mermaid
sequenceDiagram
    actor V as 訪客
    participant B as 瀏覽器
    participant S as 網站主機
    V->>B: 點選更多活動
    B->>S: 讀取 EDIT_CONTENT.md
    alt 內容載入成功
        S-->>B: 回傳 Markdown
        B->>B: 篩選已結束項目並按到期日降冪排列
        alt 有過往活動嗎？
            B-->>V: 標示已結束並保留原網址
        else 清單為空
            B-->>V: 顯示紀錄保留說明
        end
    else 無法讀取
        S-->>B: 回傳錯誤
        B-->>V: 提示稍後重新整理
    end
```

### 活動圖

```mermaid
flowchart TD
    A((開始)) --> B["點選更多活動"]
    B --> C["讀取 EDIT_CONTENT.md"]
    C --> D{"內容載入成功嗎？"}
    D -->|否| E["提示稍後重新整理"]
    D -->|是| F["篩選已結束項目並按到期日降冪排列"]
    F --> G{"有過往活動嗎？"}
    G -->|是| H["標示已結束並保留原網址"]
    G -->|否| I["顯示紀錄保留說明"]
    I --> Z((結束))
    H --> Z((結束))
    E --> Z
```

## UC3　查詢社課時間

### 循序圖

```mermaid
sequenceDiagram
    actor V as 訪客
    participant B as 瀏覽器
    participant S as 網站主機
    V->>B: 點選本學期社課時間
    B->>S: 讀取 CLASS_SCHEDULE.md
    alt 內容載入成功
        S-->>B: 回傳 Markdown
        B->>B: 解析社課頁的時間、地點與停課安排
        B-->>V: 顯示社課與停課資訊
    else 無法讀取
        S-->>B: 回傳錯誤
        B-->>V: 提示稍後重新整理
    end
```

### 活動圖

```mermaid
flowchart TD
    A((開始)) --> B["點選本學期社課時間"]
    B --> C["讀取 CLASS_SCHEDULE.md"]
    C --> D{"內容載入成功嗎？"}
    D -->|否| E["提示稍後重新整理"]
    D -->|是| F["解析社課頁的時間、地點與停課安排"]
    F --> H["顯示社課與停課資訊"]
    H --> Z((結束))
    E --> Z
```

