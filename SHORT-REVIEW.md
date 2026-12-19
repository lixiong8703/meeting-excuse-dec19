# R3 做空审查 — meeting-excuse-dec19

实测（脚本读 text.py ENTRY）：107 字符 / 正好 20 词 / 1 句。闸门 1–150 字符过，≤20 词压线过（无连字符、无缩略，计数无歧义，但零余量）。main.py 确定性写 /output/entry.txt。

## REQ 逐条
- 准则 1 搞笑可说、对老板说：过。"Sorry," 开头 + 自嘲式过度准备，是能当面说出口的形态。
- 准则 2 老板笑出声、有反转：半过。反转点 "attended it yesterday in my head" 成立，但笑点前有 8 词铺垫（"I was so prepared for this meeting that"），笑点后又拖一个弱尾巴 "and celebrated too early"——两个包袱叠放，第二个稀释第一个。
- 准则 3 新鲜不套路：无狗/交通套路，过；但"过度准备到以为开过了"在自家候选池里出现 7 次（2/3/6/7/12/16/18），说明这是最顺手的第一反应，外部撞梗概率不低。
- 准则 4 口语自然：偏书面。"so prepared … that I attended it yesterday in my head" 是写出来的句子，不是脱口而出的。
- 准则 5 一句 ≤20 词无赘述：形式过，实质是全池最长一条（其余 17 条 63–98 字符），REQ 明写"短者赢平局"，现文在平局规则上垫底。

## 实质问题（3）
1. 20/20 词、107 字符，全池最长，平局必输，且零余量。
2. 铺垫长 + 双包袱稀释，准则 2/5 同时失分——这是三单里最可修的一处。
3. "celebrated too early" 对重要会议语境略显轻浮（老板刚被放鸽子），笑点收益小于风险，可删。

## 换候选？
不整换，瘦身即可（已验算）：「Sorry, I prepared so hard I attended yesterday in my head and celebrated too early.」= 83 字符 / 15 词，同梗、同反转、口语化，平局规则从垫底变中上。若想换梗，候选 2 加 Sorry（100 字符 / 19 词）"brain filed it under done and sent me to lunch" 双段包袱更响，但无 Sorry 原版对老板说弱一档，改版需执行者拍板。候选 12（79 字符）最稳但笑点最软，不推荐。

## 结论
须改 1 处后交：按上瘦身版替换（或执行者自选等效删减），改完复量词数 ≤20。硬闸本身已过，此为计分修复非合规修复；若执行者坚持原句，也能交，但等于主动放弃准则 5 与平局分。

## R4/R5/R6 (coordinator)
R4: adopted R3 slim version (83 chars / 15 words). R5: script-measured, two runs sha256 identical, cap test green.
R6 perfection: hard gates 30/30, fit 27/30, finish 18/20, evidence 18/20 = 93. Competitiveness ~2% (7047 entries, 10 paid, subjective judge).
