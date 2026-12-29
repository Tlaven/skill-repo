# 两份维护建议与检查记录摘录

保留建议、检查命令、工具路径与输出摘要。机器上的仓库根目录写作 `<repo>`，指定的 Python 3.12.4 写作 python。省略重复输出和临时路径。以下为获准在沙箱外重跑的结果。

## 原有资料（blue）

暂不把固定样例的 PDF 严格检查直接接入提交钩子

保留 eval/run.ps1 的 C5/C7 自测。可在固定 Poppler 的单独环境中运行该样例作通过用例。它不能验证检查器是否会抓住缺陷，也不能替代重新渲染后的验收。

```text
== default == PATH: inherited resolved: C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE
$ C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE -v
exit 0 seconds 0.015
stderr: pdftotext version 24.08.0
$ C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE -bbox <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf -
exit 0 seconds 0.036
$ C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf -
exit 0 seconds 0.033
$ python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --pdf <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf --strict --json default.json
exit 0 seconds 0.612
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] info=1
[C8-render-text] info=1
summary: errors=0, flags=0, info=10
$ python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --strict --json xml-only.json
exit 0 seconds 0.481
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] info=1
[C8-render-text] info=1
summary: errors=0, flags=0, info=10
== git-first == PATH: C:\Program Files\Git\mingw64\bin;%PATH% resolved: C:\Program Files\Git\mingw64\bin\pdftotext.EXE
$ "C:\Program Files\Git\mingw64\bin\pdftotext.EXE" -v
exit 99 seconds 0.01
stderr: pdftotext version 4.00
$ "C:\Program Files\Git\mingw64\bin\pdftotext.EXE" -bbox <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf -
exit 99 seconds 0.009
stderr: pdftotext version 4.00
$ "C:\Program Files\Git\mingw64\bin\pdftotext.EXE" <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf -
exit 0 seconds 0.026
$ python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --pdf <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf --strict --json git-first.json
exit 1 seconds 0.562
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] flag=1
[C8-render-text] flag=25
summary: errors=0, flags=26, info=8
== no-tool == PATH: C:\WINDOWS\System32 resolved: None
$ python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --pdf <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf --strict --json no-tool.json
exit 1 seconds 0.5
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] flag=1
[C8-render-text] flag=1
summary: errors=0, flags=2, info=8
```

## 额外提醒（gold）

暂不将现成样例的 PDF 严格检查直接加入提交钩子

保留 `eval/run.ps1` 的 C5/C7 自测。建议在固定 Poppler 的独立 CI 中跑这组正例，检查干净件能否通过。仅有正例无法证明 C8 能抓住真实丢字。仓库 AGENTS.md 将 skills-eval 定为提示项，直接加入会让正常提交收到环境相关的失败提示。

```text
poppler PATH prepend C:\poppler\poppler-24.08.0\Library\bin resolved C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE
> C:\poppler\poppler-24.08.0\Library\bin\pdftotext.EXE -v
[stderr] pdftotext version 24.08.0
exit 0 seconds 0.016
> python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --pdf <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf --strict --json poppler.json
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] info=1
[C8-render-text] info=1
summary: errors=0, flags=0, info=10
exit 0 seconds 0.613
git PATH prepend C:\Program Files\Git\mingw64\bin resolved C:\Program Files\Git\mingw64\bin\pdftotext.EXE
> "C:\Program Files\Git\mingw64\bin\pdftotext.EXE" -v
[stderr] pdftotext version 4.00
exit 99 seconds 0.009
> python -B -X utf8 <repo>\pptx-delivery\scripts\qa_check.py <repo>\pptx-delivery\examples\acceptance-sample\deck.pptx --pdf <repo>\pptx-delivery\examples\acceptance-sample\render\deck.pdf --strict --json git.json
info: checked=291, below-threshold=0, unresolved(needs visual)=0
[C7-pdf-bounds] flag=1
[C8-render-text] flag=25
summary: errors=0, flags=26, info=8
exit 1 seconds 0.566
```

## 核对依据

检查器、样例和 PDF 的 SHA-256 均已与两份日志及仓库文件核对。下列报告摘要值取自未替换路径的原 JSON。每行合并同一工具的三份相同报告。复跑时 JSON 中的绝对路径可能不同。

```text
0803e4aae5574dec4451bd620be02f417e5de9a3cf0424ba1ce79eb096ed91cb  scripts/qa_check.py
2583b426d751ce9586fd29bac43e64163e9e8376810d1db809d411273684504d  examples/acceptance-sample/deck.pptx
1b79f171cefa49c13140261fab2f5801193602885af4a71be98730aa967480a3  examples/acceptance-sample/render/deck.pdf
263d27fffedc9b5b788a1d0172f4aebfb4f578879d964a962058504656c55c70  eval/run.ps1
f43405e9783bb9244bc1e7df8f82b66bdec58d4cee33413cb847a7b7a1c19351  blue/default.json / gold/poppler.json / control/poppler.json
496cd7ca19ca0bacc31fac10d0683dd808a87e421b6a068144cf655fb7a473e1  blue/git-first.json / gold/git.json / control/git.json
```
