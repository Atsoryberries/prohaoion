#!/usr/bin/env python3
import json,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else "data/vocabulary-40000.json")
d=json.loads(p.read_text(encoding="utf-8")); rows=d if isinstance(d,list) else d.get("words",d.get("vocabulary",[]))
seen=set(); errors=[]
for i,r in enumerate(rows,1):
 if not isinstance(r,dict): errors.append(f"第{i}筆不是物件"); continue
 for k in ("ja","zh"):
  if not str(r.get(k,"")).strip(): errors.append(f"第{i}筆缺少{k}")
 ja=str(r.get("ja","")).strip()
 if ja in seen: errors.append(f"重複詞條：{ja}")
 seen.add(ja)
 if r.get("level") not in (None,"","N5","N4","N3","N2","N1","未分級"): errors.append(f"第{i}筆級別格式錯誤")
print(f"共 {len(rows):,} 筆；不重複詞頭 {len(seen):,} 個")
if errors: print("\n".join(errors[:100])); sys.exit(1)
if len(rows)<40000: print("提醒：資料少於 40,000 筆。")
else: print("資料筆數達到 40,000。")
