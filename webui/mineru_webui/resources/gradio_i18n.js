(messages) => {
    // O idioma padrão desta distribuição é português do Brasil; o seletor preserva inglês e chinês.
    const STORAGE_KEY = "mineru-ui-lang";
    const INDEX = { en: 0, zh: 1, pt: 2 };
    const HTML_LANG = { en: "en", zh: "zh-CN", pt: "pt-BR" };
    const normalizeLocale = (value) => (value === "en" || value === "zh" || value === "pt" ? value : "pt");
    const readStoredLocale = () => {
        try {
            return typeof localStorage === "undefined" ? "" : localStorage.getItem(STORAGE_KEY) || "";
        } catch {
            return "";
        }
    };
    let currentLocale = normalizeLocale(readStoredLocale() || "pt");
    const resolveLocale = () => currentLocale;
    const localeIndex = (locale = resolveLocale()) => INDEX[normalizeLocale(locale)];
    // 参数按字面替换，不能把用户文件名中的美元符号解释为替换表达式。
    const text = (key, values = {}, locale = resolveLocale()) => {
        const template = messages[key]?.[localeIndex(locale)] ?? key;
        return template.replace(/\{(\w+)\}/g, (match, name) => String(values[name] ?? match));
    };
    // 只识别应用词典中的完整固定消息，不改写外部错误详情。
    const message = (value) => {
        const entry = Object.entries(messages).find(([, pair]) => pair.includes(value));
        return entry ? text(entry[0]) : value;
    };
    // 仅校正 MinerU 自己定义的组件文案；框架的上传提示、工具栏和页脚保留原生语言。
    const localizeProjectLabels = (root) => {
        const selectors = [
            ".mineru-upload-file > label", ".mineru-force-ocr", ".mineru-actions button",
            ".mineru-tier-label", ".mineru-page-handle-a label", ".mineru-page-handle-b label",
            ".mineru-page-number label", ".mineru-page-preset",
            ".mineru-kit-pdf-preview > label", ".mineru-kit-image-preview > label",
            ".mineru-markdown-tabs [role=tab]", ".mineru-markdown-tabs .tab-wrapper [aria-hidden] button",
            ".mineru-kit-download-options button", "#mineru-kit-examples > .label",
        ];
        root.querySelectorAll(selectors.join(",")).forEach((element) => {
            const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
            let node;
            while ((node = walker.nextNode())) {
                const original = node.textContent.trim();
                let translated = message(original);
                const tier = /^(?:解析等级：|Parsing tier: |Nível de análise: )(flash|basic|standard|advanced)(?:（[^）]*）| \([^)]*\))*$/.exec(original);
                if (tier) {
                    const unavailable = messages.tier_unavailable_suffix.some((suffix) => original.endsWith(suffix));
                    translated = text("tier_value", {
                        tier: text(`tier_${tier[1]}`), notice: unavailable ? text("tier_unavailable_suffix") : "",
                    });
                }
                if (translated !== original) node.textContent = node.textContent.replace(original, () => translated);
            }
        });
    };
    const syncLanguageControls = () => {
        if (typeof document === "undefined" || !document.documentElement) return;
        document.documentElement.lang = HTML_LANG[currentLocale];
        document.querySelectorAll?.("[data-mineru-lang]")?.forEach((button) => {
            const selected = button.getAttribute("data-mineru-lang") === currentLocale;
            button.setAttribute("aria-pressed", String(selected));
            button.classList.toggle("is-active", selected);
        });
    };
    // 自定义 HTML 只处理明确标记的叶节点或属性，绝不遍历文档正文做替换。
    const localize = (root) => {
        const locale = resolveLocale();
        const scope = root ?? (typeof document === "undefined" ? null : document);
        if (!scope?.querySelectorAll) {
            syncLanguageControls();
            return;
        }
        scope.querySelectorAll("[data-mineru-i18n-key]").forEach((item) => {
            if (item.hasAttribute("data-mineru-local-timer") || item.hasAttribute("data-mineru-local-animation")) return;
            const key = item.getAttribute("data-mineru-i18n-key");
            const value = item.getAttribute(`data-mineru-i18n-${locale}`) ?? text(key);
            const attributes = item.getAttribute("data-mineru-i18n-attr");
            if (attributes) {
                attributes.split(" ").forEach((name) => {
                    if (item.getAttribute(name) !== value) item.setAttribute(name, value);
                });
            } else if (item.textContent !== value) item.textContent = value;
        });
        localizeProjectLabels(scope);
        if (typeof document !== "undefined" && document.title !== undefined && document.title !== text("header_title")) {
            document.title = text("header_title");
        }
        syncLanguageControls();
    };
    const setLocale = (locale) => {
        currentLocale = normalizeLocale(locale);
        try {
            if (typeof localStorage !== "undefined") localStorage.setItem(STORAGE_KEY, currentLocale);
        } catch {
            // Ambientes sem armazenamento local ainda podem trocar o idioma na sessão atual.
        }
        localize();
        if (typeof window !== "undefined") {
            window.__mineruUpload?.localize?.();
            window.__mineruTier?.localize?.();
            window.__mineruPageRange?.localize?.();
            window.__mineruStatusPanel?.sync?.();
        }
    };
    const bindLanguageControls = (root) => {
        const scope = root ?? (typeof document === "undefined" ? null : document);
        if (!scope?.querySelectorAll) return;
        scope.querySelectorAll("[data-mineru-lang]").forEach((button) => {
            if (button.dataset.mineruLangBound === "true") return;
            button.dataset.mineruLangBound = "true";
            button.addEventListener("click", () => setLocale(button.getAttribute("data-mineru-lang")));
        });
        syncLanguageControls();
    };
    return { text, message, resolveLocale, localize, setLocale, bindLanguageControls };
}
