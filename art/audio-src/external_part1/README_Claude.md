# Aevora 第一章｜暫用外部配樂場景包
交付 Claude：先讀 manifest.json；下表為暫定場景配置，不是正式定案。片段位置依實際音檔時長與音量起伏挑選，未經完整人工試聽確認樂句邊界。

## 導入規則
- 主畫面優先 LIFE_MAIN；小屋可在 LIFE_MAIN 與 LIFE_WINDOW 間低頻率輪替；日常頁面切換時保持播放，不重啟。
- 商店 LIFE_SHOP；一般閱讀 LIFE_READ；魔藥成功仍用既有原創提示音，不用外部配樂當成功音效。
- 清晨、夜晚、旅行等短段僅在現有場景存在時選用，不新增遊戲機制。
- 所有剪輯段播放一次，結束自然淡出；不要把剪輯段當無縫循環。官方 loop 檔可循環，但 MP3 實機仍需確認接縫，可改用原始 OGG 或 M4A。一般背景音樂結束可留 15–40 秒安靜；此為可調參數。
- 同時間只播放一首背景配樂；切換淡入淡出約 1.5–2 秒。獨立音量控制，首次使用者互動後啟用音訊。
- 保留既有森林 B3、Donut 原創、Elara 記憶及成功提示音的配置。本包不含原創檔，不覆蓋既有原創資料庫。合成呼嚕聲禁止導入。
- 所有檔案依 ID 對應，未來可以更換路徑或音檔，不改遊戲劇情／存檔／數值。archive 檔不預設載入；按需載入，避免增加手機初始下載量。
- 於 Credits 顯示作者、原曲名稱、來源、CC BY 4.0 及剪輯註記；不標為原創，不加限制 CC BY 素材的額外權利限制。
- 完成後回報實際觸發、音量、手機播放、場景切換與循環測試；尚無法確認的事件先不啟用。

## 素材清單
| ID | 曲目 | 原音檔時間（秒） | 場景 | 播放 |
|---|---|---|---|---|
| LIFE_MAIN | Pale Warmth | 0–135.314 | 主畫面／小屋日常 | once_then_pause |
| LIFE_READ | Memories6 (Piano Solo) | 0–116.712 | 一般閱讀／安靜午後 | official_loop |
| LIFE_SHOP | Gentle Brew (official loop) | 0–96.026 | 商店／魔藥工作台日常 | official_loop |
| AMBER_FULL | Amberlight | 0–282.932 | 備用完整曲 | archive |
| ECHOES_FULL | Echoes Of Home | 0–291.762 | 備用完整曲 | archive |
| BREW_FULL | Gentle Brew | 0–193.75 | 備用完整曲 | archive |
| LIFE_DAWN | Pale Warmth | 0–40 | 清晨／短暫回到主畫面 | once |
| LIFE_EVENING | Pale Warmth | 90–132 | 夜晚／安靜小屋 | once |
| LIFE_WINDOW | Amberlight | 0–60 | 窗邊小屋／午後 | once |
| LIFE_WARM | Amberlight | 105–150 | 溫馨日常事件／非主線 | once |
| LIFE_REST | Amberlight | 255–282 | 休息／結束日常活動 | once |
| TRAVEL_START | Echoes Of Home | 0–60 | 旅行出發／世界地圖 | once |
| TRAVEL_VIEW | Echoes Of Home | 115–175 | 旅行風景揭示／非主線 | once |
| TRAVEL_HOME | Echoes Of Home | 195–245 | 旅行歸來 | once |
