# optimal-golomb-ruler

Golomb ruler 上界與下界的研究紀錄。16 輪以上的嘗試，含完整的過程、決策理由與負面結果。

線上看：<https://optimal-golomb-ruler.proof.weiqi.kids/>

## 從哪裡開始讀

先讀 **`STATUS-REPORT.md`**。那是一份誠實的總結，寫清楚目前證到哪、哪些是條件式的、哪些路線已經確認走不通。

裡面最重要的一個發現是 Theorem 26.1：Lindström 界與 Weil 界實質等價。這解釋了為什麼幾條看似不同的路線最後都停在同一個地方。

## 文件

| 檔案 | 內容 |
|---|---|
| `STATUS-REPORT.md` | 總結，先看這份 |
| `INDEX.md` | 全文索引，含 `proof.md` 各章節與對應輪次的對照表 |
| `TIMELINE.md` | 逐輪時間軸與各輪淨結果 |
| `proof.md` | 主論文，§1 到 §26 的累積內容 |
| `decisions.md` | 決策紀錄 |
| `gap-attacks/`、`exploration/` | 針對缺口的嘗試與探索過程 |
| `paper-a` | 論文草稿 |

`INDEX.md` 有標星號的幾個結果（Theorem 11.7 Singer truncation、§14.2 結構性障礙、Theorem 17.5 AG barrier）是比較實質的部分。

## 為什麼把失敗也寫進去

多數研究只發表成功的路線，於是後來的人重複撞同一道牆。這裡把每輪做了什麼、得到什麼、為什麼轉向都留著，包含沒有結果的那些輪。

---

Maintained by Light. I build and maintain websites with AI as a service: [arthurs.tw](https://arthurs.tw/?utm_source=github&utm_medium=readme&utm_campaign=oss)
