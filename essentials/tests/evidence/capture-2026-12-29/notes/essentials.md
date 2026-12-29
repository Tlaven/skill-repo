**init-project-docs · 投放残留检查［本地候选，AI 自拟判据］**

hoverster 试跑时，模板里还留着复制说明，检查却报了零警告。排查漏报时先看文件有没有进扫描范围。`iter_docs` 默认排除 `docs-templates/`，所以 `residue_hits` 单独补扫 `docs-templates/` 和 `docs/templates/`，按路径去重。其他一致性检查仍可沿用活文档范围。

对照 `tests/test_scripts.py` 的 `test_delivery_residue_covers_deployed_templates`，在两个模板目录各放一份同样的样例，比较只用 `iter_docs` 和保留补扫时的输出。若只用前者也能在启用活文档清单和 `--all-docs` 两种模式下对每份样例的第 3 行各报一次，便可撤掉补扫。