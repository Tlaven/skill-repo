投放残留检查要按模板实际落点验证。`iter_docs` 默认排除 `docs-templates/`，只扫活文档时，即使模板副本还留着“复制本文件到……”也会报零警告。验收时可在 `docs-templates/` 和 `docs/templates/` 各放一份带这行提示的副本，确认 `[delivery-residue]` 对每处都报出正确的文件和行号，且只报一次。
