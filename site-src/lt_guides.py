"""Phase 2 High-Intent Blue-Ocean SEO Guides for LocalTranslate (6 guides x 6 priority markets = 36 articles + 6 hubs)."""

GUIDE_LANGS = ["en", "zh-Hans", "zh-Hant", "ja", "ko", "de"]

GUIDE_HUB = {
    "en": {
        "nav": "Guides",
        "title": "Offline Mac Translation, MLX & Bilingual Extension Guides | LocalTranslate",
        "h1": "Offline Mac Translation & Local MLX Guides",
        "desc": "Practical setup guides for Safari offline bilingual translation, connecting Immersive Translate without Ollama CORS errors, choosing Apple Silicon MLX models, and eliminating cloud translation API fees.",
        "read_more": "Read guide →",
        "related": "Related Guides",
        "try_tool": "Open Interactive Calculator →",
    },
    "zh-Hans": {
        "nav": "实战指南",
        "title": "Mac 离线翻译、MLX 模型与沉浸式翻译本地化实战指南 | 本地翻译",
        "h1": "Mac 离线翻译与 Apple Silicon MLX 实战指南",
        "desc": "覆盖 Safari 离线双语网页翻译、沉浸式翻译免折腾 Ollama CORS、8GB/16GB Apple Silicon MLX 模型实测推荐、跨平台 Chrome 扩展配 Ollama/DeepSeek，以及零云端账单隐私翻译全流程。",
        "read_more": "阅读全文 →",
        "related": "相关指南",
        "try_tool": "打开在线计算器 →",
    },
    "zh-Hant": {
        "nav": "實戰指南",
        "title": "Mac 離線翻譯、MLX 模型與雙語擴充功能指南 | 本地翻譯",
        "h1": "Mac 離線翻譯與 Apple Silicon MLX 實戰指南",
        "desc": "完整教學 Safari 離線雙語網頁翻譯、免折騰 Ollama CORS 接入沉浸式翻譯、Apple Silicon MLX 模型挑選，以及免費跨平台 Chrome 雙語擴充功能設定。",
        "read_more": "閱讀全文 →",
        "related": "相關指南",
        "try_tool": "開啟線上計算機 →",
    },
    "ja": {
        "nav": "実践ガイド",
        "title": "Mac オフライン翻訳・Apple Silicon MLX・バイリンガル拡張ガイド | ローカル翻訳",
        "h1": "Mac オフライン翻訳・MLX 実践ガイド",
        "desc": "Safari での完全オフライン・バイリンガル翻訳、Ollama の CORS エラーなしで Immersive Translate を連携する方法、8GB/16GB Mac 向け MLX 翻訳モデル比較を解説。",
        "read_more": "ガイドを読む →",
        "related": "関連ガイド",
        "try_tool": "オンライン診断ツールを使う →",
    },
    "ko": {
        "nav": "실전 가이드",
        "title": "Mac 오프라인 번역 · Apple Silicon MLX · 이중언어 확장 가이드 | 로컬 번역",
        "h1": "Mac 오프라인 번역 및 MLX 실전 가이드",
        "desc": "Safari 오프라인 이중언어 웹 번역, Ollama CORS 오류 없이 Immersive Translate 연동, Apple Silicon 8GB/16GB MLX 번역 모델 추천과 클라우드 API 비용 절감 방법을 정리했습니다.",
        "read_more": "가이드 보기 →",
        "related": "관련 가이드",
        "try_tool": "온라인 계산기 열기 →",
    },
    "de": {
        "nav": "Ratgeber",
        "title": "Offline Mac-Übersetzung, MLX-Modelle & Browser-Erweiterungen | Lokale Übersetzung",
        "h1": "Offline Mac-Übersetzung & Apple Silicon MLX Ratgeber",
        "desc": "Praxisanleitungen für zweisprachige Offline-Übersetzung in Safari, Immersive Translate ohne Ollama-CORS-Fehler, Apple Silicon MLX-Modelle und Chrome-Erweiterungen ohne Cloud-Kosten.",
        "read_more": "Ratgeber lesen →",
        "related": "Weitere Ratgeber",
        "try_tool": "Zum Online-Rechner →",
    },
}

GUIDES = [
    {
        "slug": "safari-offline-bilingual-translate",
        "ct": "g_safari",
        "tool": "mac-mlx-calculator",
        "hero_img": "1_overview.webp",
        "locales": {
            "en": {
                "title": "Safari Offline Bilingual Webpage Translation on Mac (No Cloud API) | LocalTranslate",
                "h1": "How to Translate Webpages Bilingually Offline in Safari on Mac",
                "desc": "Apple Safari's built-in translate replaces original text instead of showing bilingual paragraphs, while cloud extensions upload your pages. Here is how to get 100% offline bilingual translation in Safari on Apple Silicon Mac.",
                "summary": "Compare Apple native Safari Translate, cloud extensions, and LocalTranslate's built-in offline MLX Safari bilingual extension.",
                "body": """
      <p>Mac users looking for <strong>offline bilingual webpage translation in Safari</strong> usually run into a frustrating gap: Apple's native Safari Translate works offline for a few languages but <em>replaces</em> the original text completely, while popular bilingual extensions rely on paid cloud APIs and send every paragraph to external servers.</p>
      <h2>Why LocalTranslate Closes the Safari Bilingual Gap</h2>
      <ul>
        <li><strong>Bundled native Safari extension:</strong> Installed right inside LocalTranslate for Mac—enable it once in <em>Safari › Settings › Extensions</em> with zero API keys.</li>
        <li><strong>True bilingual &amp; translation-only modes:</strong> Press <code>Option+A</code> anytime to toggle dual-language paragraphs across <strong>49 languages</strong> with 4 curated reading styles and faithful page layout.</li>
        <li><strong>100% on-device Apple Silicon MLX:</strong> Runs compact quantized models starting from ~1 GB (<code>Hy-MT2 1.8B · 4-bit</code>) entirely inside unified memory—no text ever leaves your Mac.</li>
        <li><strong>Privacy-first hash-keyed local cache:</strong> Re-visiting paragraphs renders instantly without storing readable webpage text on disk.</li>
      </ul>
      <h2>3-Step Setup on macOS 14+</h2>
      <ol>
        <li>Install <strong>LocalTranslate</strong> from the Mac App Store and download a lightweight MLX model (check your Mac's ideal fit in our <a href="{tool_url}">Apple Silicon MLX Model Calculator</a>).</li>
        <li>Open <em>Safari › Settings › Extensions</em> and enable the LocalTranslate Safari extension.</li>
        <li>Visit any foreign article and press <code>Option+A</code> to read original and translated paragraphs side-by-side—even on airplane Wi-Fi or corporate intranets.</li>
      </ol>
""",
                "faqs": [
                    ("Does Apple's built-in Safari Translate support bilingual side-by-side view?", "No. Apple's native Safari Translate replaces the original webpage text completely and does not display original and translated paragraphs together."),
                    ("Does LocalTranslate's Safari extension require an API key or internet connection?", "No. Once you download an MLX translation model inside LocalTranslate on your Apple Silicon Mac, Safari bilingual translation runs 100% offline over localhost with zero cloud fees."),
                ],
            },
            "zh-Hans": {
                "title": "Mac Safari 离线双语网页翻译终极方案（免云端 API）| 本地翻译",
                "h1": "如何在 Mac 的 Safari 中实现 100% 离线双语对照翻译",
                "desc": "Safari 原生翻译不支持双语对照，主流双语扩展又依赖云端 API 按量扣费。本文教你用本地翻译内置 Safari 扩展 + Apple Silicon MLX 实现零上传、免联网双语阅读。",
                "summary": "补齐 Safari 生态空白：无需云端 API Key，直接在 Apple Silicon 本机离线双语阅读 49 种语言网页。",
                "body": """
      <p>想在 macOS 的 Safari 里<strong>离线看双语对照网页</strong>，过去几乎无解：苹果原生翻译虽然支持部分离线语种，但会直接替换掉原文；而常见的双语扩展需要配置云端 API，既产生持续账单，又会把网页正文上传到第三方服务器。</p>
      <h2>本地翻译如何一次解决 Safari 离线双语痛点</h2>
      <ul>
        <li><strong>原生内置 Safari 扩展：</strong>无需折腾第三方脚本，在 <em>Safari › 设置 › 扩展</em> 中勾选即可零配置启用。</li>
        <li><strong>49 种语言双语对照 + 4 套排版样式：</strong>随时按 <code>Option+A</code> 在「双语对照」与「仅译文」之间切换，完整保留网页排版与代码块。</li>
        <li><strong>Apple Silicon 本机 MLX 推理：</strong>最低仅需约 1 GB 的 <code>Hy-MT2 1.8B · 4-bit</code> 模型即可流畅运行，断网、飞机上或公司内网照常秒翻。</li>
        <li><strong>隐私优先本地哈希缓存：</strong>重复段落瞬间命中缓存，原文与译文永不上传服务器。</li>
      </ul>
      <h2>3 步开启 Safari 离线双语阅读</h2>
      <ol>
        <li>安装 <strong>本地翻译（LocalTranslate）</strong> 并在模型中心下载轻量模型（不确定选哪款？先用 <a href="{tool_url}">Apple Silicon MLX 模型计算器</a> 一键匹配）。</li>
        <li>打开 <em>Safari › 设置 › 扩展</em>，勾选启用本地翻译扩展并允许访问网页。</li>
        <li>打开任意外文技术文档或新闻，按下 <code>Option+A</code> 即可沉浸式双语对照阅读。</li>
      </ol>
""",
                "faqs": [
                    ("Safari 原生翻译为什么不能双语对照？", "苹果系统自带的 Safari 翻译只能整页替换原文，无法在原文下方同步保留双语对照段落，也不便于学习外语或核对专业术语。"),
                    ("本地翻译的 Safari 扩展需要额外付费或填 API Key 吗？", "不需要填任何 API Key。Safari 扩展随 Mac 客户端原生内置，免费版每天提供 18,888 输出 Token（约够每天阅读 18–24 篇完整外文网页）。"),
                ],
            },
            "zh-Hant": {
                "title": "Mac Safari 離線雙語網頁翻譯方案（免雲端 API）| 本地翻譯",
                "h1": "如何在 Mac Safari 實現 100% 離線雙語對照翻譯",
                "desc": "Safari 原生翻譯無法雙語對照，雲端擴充功能又需外傳內文。了解如何以本地翻譯內建 Safari 擴充功能搭配 Apple Silicon MLX 離線閱讀 49 種語言。",
                "summary": "免 API Key、免聯網，在 macOS Safari 一鍵開啟雙語對照網頁閱讀。",
                "body": """
      <p>Apple 內建的 Safari 翻譯會直接覆蓋原文，而常見雙語擴充功能大多依賴雲端 API。<strong>本地翻譯（LocalTranslate）</strong>將原生 Safari 雙語擴充功能與 Apple Silicon MLX 離線模型整合在一起，開啟即可使用。</p>
      <h2>核心優勢</h2>
      <ul>
        <li><strong>內建 Safari 擴充功能：</strong>於 <em>Safari › 設定 › 延伸功能</em> 勾選即可零設定連線本機引擎。</li>
        <li><strong>支援 49 種語言與 4 種樣式：</strong>按 <code>Option+A</code> 隨時切換雙語對照或純譯文模式。</li>
        <li><strong>最低 ~1 GB 輕量 MLX 模型：</strong>可先用 <a href="{tool_url}">MLX 模型計算機</a> 挑選最適合你 Mac 記憶體的模型。</li>
      </ul>
""",
                "faqs": [
                    ("離線時真的完全不需網路嗎？", "是的。模型下載完成後，Safari 擴充功能直接透過本機 127.0.0.1 呼叫 MLX 推論，全程不經過任何雲端伺服器。"),
                ],
            },
            "ja": {
                "title": "Mac Safari で完全オフライン・バイリンガル翻訳する方法（API 課金ゼロ）| ローカル翻訳",
                "h1": "Mac の Safari でオフライン・バイリンガル翻訳を使う方法",
                "desc": "Safari 標準翻訳は原文が消えてしまい、クラウド拡張は API 料金やプライバシーが心配。Apple Silicon MLX と内蔵 Safari 拡張で完全オフラインの対訳表示を実現します。",
                "summary": "API キー不要・完全ローカルで Safari のウェブページを 49 言語バイリンガル翻訳する手順。",
                "body": """
      <p>Safari 標準の翻訳機能はページ全体を置き換えてしまうため、原文と訳文を並べて読むバイリンガル表示ができません。一方、クラウド型拡張機能は API 料金や社内文書・閲覧履歴の外部送信がネックになります。</p>
      <h2>ローカル翻訳の内蔵 Safari 拡張なら 1 ステップで解決</h2>
      <ul>
        <li><strong>アプリ同梱のネイティブ Safari 拡張：</strong><em>Safari › 設定 › 機能拡張</em> でオンにするだけ。</li>
        <li><strong>49 言語・4 スタイル対応：</strong><code>Option+A</code> でバイリンガル表示と訳文のみ表示を瞬時に切替。</li>
        <li><strong>約 1 GB からの Apple Silicon MLX モデル：</strong>お使いの Mac に最適なモデルは <a href="{tool_url}">MLX モデル診断ツール</a> で確認できます。</li>
      </ul>
""",
                "faqs": [
                    ("Safari 標準翻訳との一番の違いは何ですか？", "原文を残したまま直下に訳文を表示するバイリンガル表示に対応し、しかも Apple Silicon 上の MLX モデルで完全オフライン動作する点です。"),
                ],
            },
            "ko": {
                "title": "Mac Safari 오프라인 이중언어 웹 번역 가이드 (클라우드 API 불필요) | 로컬 번역",
                "h1": "Mac Safari에서 100% 오프라인 이중언어 웹 번역하는 방법",
                "desc": "Apple 기본 Safari 번역은 원문을 대체해 버리고, 클라우드 확장은 API 비용이 발생합니다. Apple Silicon MLX와 내장 Safari 확장으로 완전 오프라인 이중언어 번역을 사용해 보세요.",
                "summary": "API 키 없이 macOS Safari에서 49개 언어 이중언어 번역을 오프라인으로 실행하는 방법.",
                "body": """
      <p>macOS Safari 기본 번역은 원문을 통째로 덮어쓰기 때문에 원문과 번역문을 함께 보며 읽기 어렵습니다. <strong>로컬 번역(LocalTranslate)</strong>은 macOS 앱에 Safari 이중언어 확장을 기본 내장하고 Apple Silicon MLX로 100% 오프라인 실행합니다.</p>
      <ul>
        <li><strong>설정 10초 완료:</strong> <em>Safari › 설정 › 확장 프로그램</em>에서 활성화하면 API 키 없이 즉시 동작합니다.</li>
        <li><strong>단축키 <code>Option+A</code>:</strong> 49개 언어 이중언어 모드와 번역문 전용 모드를 즉시 전환합니다.</li>
        <li><strong>내 Mac 맞춤 모델 확인:</strong> <a href="{tool_url}">MLX 모델 계산기</a>에서 8GB/16GB Mac에 가장 빠른 모델을 확인하세요.</li>
      </ul>
""",
                "faqs": [
                    ("무료 버전에서도 Safari 확장을 쓸 수 있나요?", "네, 무료 버전도 매일 18,888 출력 토큰과 내장 Safari 이중언어 확장을 그대로 제공합니다."),
                ],
            },
            "de": {
                "title": "Safari Offline-Übersetzung zweisprachig auf dem Mac (Ohne Cloud-API) | Lokale Übersetzung",
                "h1": "Webseiten in Safari auf dem Mac 100% offline zweisprachig übersetzen",
                "desc": "Apples integrierte Safari-Übersetzung ersetzt den Originaltext. Mit der eingebauten Safari-Erweiterung von LocalTranslate und Apple Silicon MLX lesen Sie 49 Sprachen offline zweisprachig.",
                "summary": "Ohne API-Key und ohne Cloud-Upload: Zweisprachige Offline-Übersetzung direkt in macOS Safari.",
                "body": """
      <p>Apples eingebaute Safari-Übersetzung überschreibt den Originaltext, während Cloud-Erweiterungen jede besuchte Webseite an externe Server senden. <strong>LocalTranslate</strong> bündelt eine native Safari-Erweiterung mit kompakten Apple-Silicon-MLX-Modellen ab ca. 1 GB.</p>
      <ul>
        <li><strong>Sofort einsatzbereit:</strong> In <em>Safari › Einstellungen › Erweiterungen</em> aktivieren—kein API-Schlüssel nötig.</li>
        <li><strong>49 Sprachen &amp; 4 Lesestile:</strong> Mit <code>Option+A</code> jederzeit zwischen zweisprachig und reiner Übersetzung umschalten.</li>
        <li><strong>Passendes Modell finden:</strong> Nutzen Sie unseren <a href="{tool_url}">Apple Silicon MLX-Modellrechner</a> für Ihren Mac.</li>
      </ul>
""",
                "faqs": [
                    ("Werden Webseiten-Inhalte an einen Server gesendet?", "Nein. Alle Übersetzungen laufen lokal im Arbeitsspeicher Ihres Macs über Apple MLX."),
                ],
            },
        },
    },
    {
        "slug": "immersive-translate-local-mlx-mac",
        "ct": "g_imm",
        "tool": "api-cost-calculator",
        "hero_img": "7_settings.webp",
        "locales": {
            "en": {
                "title": "Connect Immersive Translate to Local MLX on Mac (Zero Ollama CORS Errors) | LocalTranslate",
                "h1": "Use Immersive Translate Locally on Mac Without Ollama CORS Headaches",
                "desc": "Tired of Failed to fetch errors, OLLAMA_ORIGINS terminal hacks, and reconfiguring model names? Connect Immersive Translate or any OpenAI-compatible plugin to LocalTranslate in 30 seconds.",
                "summary": "Drop-in localhost OpenAI endpoint (127.0.0.1:18081) with fixed model alias local-translate for browser translation plugins.",
                "body": """
      <p>Many Mac users try to hook <strong>Immersive Translate</strong> or similar browser translation plugins up to Ollama so they can stop paying cloud API fees—only to hit <code>Failed to fetch</code> CORS errors, Terminal environment variable hacks (<code>OLLAMA_ORIGINS="*"</code>), and slow generic chat models.</p>
      <h2>Why LocalTranslate Is Built Specifically for Browser Translation Plugins</h2>
      <ul>
        <li><strong>Zero Terminal, zero CORS config:</strong> Toggle the local server on from the macOS menu bar and it immediately listens on <code>http://127.0.0.1:18081/v1/chat/completions</code>.</li>
        <li><strong>Fixed model alias (<code>local-translate</code>):</strong> Switch between Hy-MT2 1.8B, TranslateGemma 4B, or custom Hugging Face MLX models from the menu bar <em>without ever editing your browser plugin settings again</em>.</li>
        <li><strong>Higher throughput on Apple Silicon:</strong> Native MLX inference + configurable decode concurrency (1–2 Free, 3–4 Pro) keeps full-page translation snappy.</li>
      </ul>
      <h2>Exact 3-Field Configuration</h2>
      <pre><code>API Endpoint: http://127.0.0.1:18081/v1/chat/completions
Model Name:   local-translate
API Key:      local-translate (any non-empty string)</code></pre>
      <p>Want to see how much switching away from DeepL or OpenAI API saves you every year? Check our <a href="{tool_url}">Translation API Cost Savings Calculator</a>. Prefer zero configuration? Try our official Chrome &amp; Safari extensions which auto-connect to LocalTranslate out of the box.</p>
""",
                "faqs": [
                    ("Why do I get 'Failed to fetch' when connecting Immersive Translate to Ollama?", "Browser extensions send cross-origin requests that Ollama blocks by default unless you restart it with OLLAMA_ORIGINS=\"*\". LocalTranslate's localhost gateway handles browser plugin requests natively with zero Terminal flags."),
                    ("Do I need to update my plugin settings when I switch MLX models?", "No. Because LocalTranslate exposes the stable alias local-translate, changing the active model in the menu bar takes effect immediately for every connected plugin."),
                ],
            },
            "zh-Hans": {
                "title": "沉浸式翻译接入 Mac 本地模型避坑：免 Ollama CORS 报错一键配置 | 本地翻译",
                "h1": "沉浸式翻译接入 Mac 本地 MLX 模型教程（告别 Ollama CORS 与终端折腾）",
                "desc": "受够了 Ollama 配置 OLLAMA_ORIGINS 报错、Failed to fetch 和每次换模型重改插件？用本地翻译 127.0.0.1:18081 固定别名 local-translate，30 秒零报错跑通。",
                "summary": "免敲终端命令、不报 CORS 错，一行地址让沉浸式翻译/Bob/Pot 直连 Apple Silicon MLX 本地引擎。",
                "body": """
      <p>很多 Mac 用户想给<strong>沉浸式翻译（Immersive Translate）</strong>或 Bob / Pot 接本地模型省掉云端 API 费用，但用 Ollama 经常踩坑：终端环境变量 <code>OLLAMA_ORIGINS="*"</code> 不生效、浏览器报 <code>Failed to fetch</code>、通用对话模型翻译生硬且每次切换模型都要重新改插件配置。</p>
      <h2>为什么用本地翻译当后端更省心？</h2>
      <ul>
        <li><strong>免终端、免 CORS 配置：</strong>在 macOS 菜单栏一键启动本地网关，默认监听 <code>http://127.0.0.1:18081/v1/chat/completions</code>，端口可自定义（1024–65535）。</li>
        <li><strong>固定模型别名 <code>local-translate</code>：</strong>在菜单栏随时切换 7 款精选 MLX 翻译模型或自定义 Hugging Face 模型，<strong>浏览器插件里一次也不用重改模型名</strong>。</li>
        <li><strong>支持并发解码：</strong>原生 Apple MLX 推理叠加并发解码（免费版 1–2 并发，Pro 3–4 并发），刷长文不排队。</li>
      </ul>
      <h2>3 项复制即用配置</h2>
      <pre><code>接口地址：http://127.0.0.1:18081/v1/chat/completions
模型名称：local-translate
API Key：随便填任意字符（本机不校验）</code></pre>
      <p>想算一下换成本地后端一年能省多少 DeepL / OpenAI 账单？点开 <a href="{tool_url}">翻译 API 省钱计算器</a> 立刻测算。如果连这 3 项都懒得填，直接用本地翻译官方 Safari / Chrome 扩展即可零配置自动联动。</p>
""",
                "faqs": [
                    ("为什么沉浸式翻译连 Ollama 老是报 Failed to fetch？", "浏览器扩展请求本机端口属于跨域（CORS），Ollama 默认拦截跨域请求且常因 launchctl/GUI 启动方式不同导致环境变量失效。本地翻译原生面向浏览器翻译插件设计，开箱即通。"),
                    ("端口 18081 被占用怎么办？", "在本地翻译设置中可改为 1024–65535 任意可用端口，即时生效，同步改一下插件里的端口号即可。"),
                ],
            },
            "zh-Hant": {
                "title": "沉浸式翻譯接入 Mac 本機 MLX 模型教學（免 Ollama CORS 報錯）| 本地翻譯",
                "h1": "沉浸式翻譯直連 Mac 本機 MLX 模型（免終端機、免 CORS 設定）",
                "desc": "不用再折騰 OLLAMA_ORIGINS 與 Failed to fetch 錯誤。30 秒填入 127.0.0.1:18081 與固定別名 local-translate 即可離線雙語翻譯。",
                "summary": "三欄貼上即用，讓瀏覽器翻譯外掛穩定呼叫 Apple Silicon MLX 本地引擎。",
                "body": """
      <p>在 Mac 上透過 <strong>本地翻譯（LocalTranslate）</strong>啟動本機 OpenAI 相容介面，即可讓沉浸式翻譯等外掛直接呼叫 Apple Silicon MLX 模型，免敲終端機指令也不會遇到 CORS 跨域攔截。</p>
      <pre><code>API 端點：http://127.0.0.1:18081/v1/chat/completions
模型名稱：local-translate
API Key：任意字元</code></pre>
      <p>立即使用 <a href="{tool_url}">API 省錢計算機</a> 估算每年能省下多少雲端翻譯帳單。</p>
""",
                "faqs": [
                    ("切換模型時需要重改外掛設定嗎？", "不需要。固定別名 local-translate 會自動對應你在選單列目前啟用的 MLX 模型。"),
                ],
            },
            "ja": {
                "title": "Immersive Translate を Mac ローカル MLX に接続（Ollama CORS エラー解消）| ローカル翻訳",
                "h1": "Ollama の CORS エラーなしで Immersive Translate を Mac ローカル実行する方法",
                "desc": "OLLAMA_ORIGINS のターミナル設定や Failed to fetch エラーは不要。127.0.0.1:18081 と固定モデル名 local-translate で 30 秒設定。",
                "summary": "ターミナル不要・固定エイリアス local-translate でブラウザ翻訳拡張を Apple Silicon MLX に直結。",
                "body": """
      <p>Immersive Translate をローカル LLM で動かそうとして <code>OLLAMA_ORIGINS="*"</code> の CORS 問題でつまずく方は少なくありません。<strong>ローカル翻訳</strong>ならメニューバーからワンクリックでローカル OpenAI 互換 API を起動できます。</p>
      <pre><code>API URL:   http://127.0.0.1:18081/v1/chat/completions
Model:     local-translate
API Key:   local-translate（任意の文字列）</code></pre>
      <p>クラウド API からの年間節約額は <a href="{tool_url}">API 節約シミュレーター</a> で今すぐ試算できます。</p>
""",
                "faqs": [
                    ("モデルを切り替えるたびに拡張機能の設定変更が必要ですか？", "不要です。固定エイリアス local-translate を使うため、メニューバーでモデルを替えるだけで即反映されます。"),
                ],
            },
            "ko": {
                "title": "Immersive Translate Mac 로컬 MLX 연동 (Ollama CORS 오류 해결) | 로컬 번역",
                "h1": "Ollama CORS 오류 없이 Mac에서 Immersive Translate 로컬 연동하기",
                "desc": "터미널 환경변수 설정이나 Failed to fetch 오류 없이 127.0.0.1:18081과 고정 별칭 local-translate로 30초 만에 연동하세요.",
                "summary": "브라우저 번역 확장용 고정 모델 별칭 local-translate와 로컬 OpenAI 호환 서버 설정 가이드.",
                "body": """
      <p><strong>로컬 번역(LocalTranslate)</strong>의 로컬 게이트웨이를 켜면 별도 터미널 설정 없이 Immersive Translate 등 OpenAI 호환 확장과 즉시 연동됩니다.</p>
      <pre><code>API Endpoint: http://127.0.0.1:18081/v1/chat/completions
Model Name:   local-translate
API Key:      local-translate</code></pre>
      <p>연간 클라우드 API 절감액은 <a href="{tool_url}">API 절감 계산기</a>에서 바로 확인해 보세요.</p>
""",
                "faqs": [
                    ("모델을 바꿀 때마다 플러그인 설정을 고쳐야 하나요?", "아니요. 고정 별칭 local-translate 덕분에 메뉴 막대에서 모델만 바꾸면 즉시 반영됩니다."),
                ],
            },
            "de": {
                "title": "Immersive Translate lokal auf dem Mac ohne Ollama CORS-Fehler nutzen | Lokale Übersetzung",
                "h1": "Immersive Translate mit lokalem Apple Silicon MLX verbinden (Ohne Ollama-CORS)",
                "desc": "Kein Terminal, kein OLLAMA_ORIGINS-Hack: Verbinden Sie Immersive Translate über 127.0.0.1:18081 und den festen Alias local-translate in 30 Sekunden.",
                "summary": "Lokaler OpenAI-kompatibler Endpunkt für Browser-Übersetzungsplugins ohne Cloud-API-Gebühren.",
                "body": """
      <p>Wer Immersive Translate mit Ollama betreibt, stößt oft auf <code>Failed to fetch</code>-CORS-Fehler. <strong>LocalTranslate</strong> startet per Klick einen lokalen OpenAI-kompatiblen Server mit festem Modell-Alias <code>local-translate</code>.</p>
      <pre><code>API-URL:   http://127.0.0.1:18081/v1/chat/completions
Modell:    local-translate
API-Key:   local-translate</code></pre>
      <p>Berechnen Sie Ihre jährliche Ersparnis im <a href="{tool_url}">API-Sparrechner</a>.</p>
""",
                "faqs": [
                    ("Muss ich das Plugin beim Modellwechsel neu konfigurieren?", "Nein—dank des festen Alias local-translate wirkt jeder Modellwechsel in der Menüleiste sofort."),
                ],
            },
        },
    },
    {
        "slug": "apple-silicon-mlx-translation-models",
        "ct": "g_mlx",
        "tool": "mac-mlx-calculator",
        "hero_img": "4_metrics.webp",
        "locales": {
            "en": {
                "title": "Best Local MLX Translation Models for 8GB, 16GB & 32GB Apple Silicon Macs (2026) | LocalTranslate",
                "h1": "Best Local MLX Translation Models for 8GB, 16GB & 32GB Macs",
                "desc": "Compare Hy-MT2 1.8B 4-bit (~1 GB), TranslateGemma 4B, and 7B–8B MLX models on M1, M2, M3, and M4 Macs by RAM footprint, TTFT, and decode speed.",
                "summary": "Match your exact Apple Silicon RAM tier to the fastest 4-bit MLX translation model without SSD memory swap.",
                "body": """
      <p>Choosing the wrong local translation model on an Apple Silicon Mac leads to either sluggish 5 tok/s SSD swapping or mediocre phrasing. Because translation is memory-bandwidth bound, the optimal model depends directly on your Mac's <strong>Unified Memory</strong> and chip tier.</p>
      <h2>Recommended MLX Tiers by Mac Memory</h2>
      <ul>
        <li><strong>8 GB Macs (Base M1 / M2 / M3):</strong> Stay under ~3 GB active footprint so Safari/Chrome stays responsive. Start with <strong>Hy-MT2 1.8B · 4-bit (~1.1 GB)</strong> for instant webpage translation, or <strong>TranslateGemma 4B · 4-bit (~2.6 GB)</strong> for richer multilingual accuracy.</li>
        <li><strong>16 GB Macs (Sweet Spot):</strong> Roughly 11–12 GB available headroom. Comfortably runs <strong>TranslateGemma 4B</strong> at high throughput (55–90 tok/s on M3/M4) or <strong>7B–8B 4-bit instruct models</strong> for nuanced technical prose.</li>
        <li><strong>24 GB – 64 GB+ Macs (Pro / Max):</strong> Unlock 14B+ custom Hugging Face MLX models via LocalTranslate Pro with 3–4 concurrent decode streams and near-cloud literary fidelity.</li>
      </ul>
      <h2>Measure Real Speed on Your Own Machine</h2>
      <p>Use our <a href="{tool_url}">Interactive Apple Silicon MLX Model Calculator</a> to estimate speed before downloading, then verify actual average/max/min tokens/sec, TTFT, and 7-day speed trends inside <strong>LocalTranslate's</strong> built-in real on-device benchmark dashboard.</p>
""",
                "faqs": [
                    ("What is the smallest practical offline translation model for Mac?", "Hy-MT2 1.8B (4-bit MLX) takes only ~1 GB of disk space and runs at blistering speed even on an 8GB base M1 MacBook Air."),
                    ("Can I import my own Hugging Face MLX models?", "Yes. LocalTranslate includes 7 curated MLX models out of the box, and Pro lets you search and import any compatible Hugging Face MLX model with custom prompt templates and stop sequences."),
                ],
            },
            "zh-Hans": {
                "title": "8GB / 16GB / 32GB Apple Silicon Mac 本地 MLX 翻译模型推荐与实测（2026）| 本地翻译",
                "h1": "8GB / 16GB / 32GB Mac 该选哪款本地 MLX 翻译模型？",
                "desc": "横向对比 Hy-MT2 1.8B（约 1 GB）、TranslateGemma 4B 与 7B–8B MLX 模型在 M1–M4 Mac 上的内存占用、首字延迟（TTFT）与吞吐速度，避免 8GB 内存卡顿。",
                "summary": "按统一内存精准匹配最流畅的 4-bit MLX 开源翻译模型，兼顾浏览器多开不触发磁盘交换。",
                "body": """
      <p>在 Apple Silicon Mac 上跑本地翻译，选错参数量极易触发 SSD 内存交换导致卡顿，或者牺牲过多译文质量。由于本地推理高度受限于<strong>内存带宽与可用统一内存</strong>，按你的机型档位选型最关键：</p>
      <h2>按 Mac 统一内存分档推荐</h2>
      <ul>
        <li><strong>8 GB 内存（M1 / M2 / M3 入门款）：</strong>系统与浏览器通常占用 3.5–4 GB，建议模型常驻控制在 3 GB 以内。首选约 1.1 GB 的 <strong>Hy-MT2 1.8B · 4-bit</strong>（双语刷网页极快），或 <strong>TranslateGemma 4B · 4-bit</strong>（约 2.6 GB）。</li>
        <li><strong>16 GB 内存（黄金甜点）：</strong>可用余量约 11–12 GB，既可高速运行 4B 专用翻译模型，也能从容驾驭 <strong>7B–8B 4-bit</strong> 多语种模型处理技术文档与长段精翻。</li>
        <li><strong>24 GB – 64 GB+（Pro / Max 机型）：</strong>宽内存带宽叠加本地翻译 Pro 的 3–4 并发解码，可直接从 Hugging Face 导入 14B+ 自定义 MLX 模型并配专属提示词模板。</li>
      </ul>
      <h2>先测算，再本机实测</h2>
      <p>你可以先在 <a href="{tool_url}">Apple Silicon MLX 模型计算器</a> 中输入芯片和内存查看预估速度，再在<strong>本地翻译</strong>内置的性能看板里直接对比每个模型在你这台 Mac 上的真实 TTFT、平均/峰值 tok/s 与 7 天吞吐曲线。</p>
""",
                "faqs": [
                    ("下载模型太慢或连不上 Hugging Face 怎么办？", "本地翻译的模型中心内置下载源切换，支持一键切到 hf-mirror.com 镜像源并支持断点续传，已下载分片不会丢失。"),
                    ("除了精选的 7 款模型，还能自己导入其他 MLX 模型吗？", "可以。Pro 版本支持直接搜索并导入任意兼容的 Hugging Face MLX 模型，并可保存可复用的提示词模板与停止词。"),
                ],
            },
            "zh-Hant": {
                "title": "8GB / 16GB / 32GB Apple Silicon Mac 本機 MLX 翻譯模型推薦 | 本地翻譯",
                "h1": "8GB / 16GB / 32GB Mac 本機 MLX 翻譯模型挑選指南",
                "desc": "比較 Hy-MT2 1.8B、TranslateGemma 4B 與 7B–8B MLX 模型在不同記憶體 Mac 上的速度與佔用。",
                "summary": "依 Mac 統一記憶體容量挑選最順暢、不卡頓的 4-bit MLX 翻譯模型。",
                "body": """
      <p>8GB Mac 推薦從 ~1 GB 的 <strong>Hy-MT2 1.8B · 4-bit</strong> 起步；16GB 以上可順暢運行 4B 至 8B MLX 翻譯模型。先到 <a href="{tool_url}">MLX 模型計算機</a> 試算你的機型速度，並在本地翻譯內建監測面板查看真實 TTFT 與 tok/s。</p>
""",
                "faqs": [
                    ("支援從 Hugging Face 匯入自訂模型嗎？", "支援。本地翻譯內建 7 款精選模型，Pro 版還可搜尋並匯入任意相容的 Hugging Face MLX 模型。"),
                ],
            },
            "ja": {
                "title": "8GB・16GB・32GB Apple Silicon Mac 向け MLX 翻訳モデル比較（2026）| ローカル翻訳",
                "h1": "8GB / 16GB / 32GB Mac に最適な MLX ローカル翻訳モデルの選び方",
                "desc": "Hy-MT2 1.8B（約1GB）、TranslateGemma 4B、7B–8B MLX モデルをメモリ消費量・TTFT・生成速度で比較します。",
                "summary": "スワップを避けつつ最高速で動く Apple Silicon 向け 4-bit MLX モデルの選び方。",
                "body": """
      <p>8GB Mac では約 1.1 GB の <strong>Hy-MT2 1.8B · 4-bit</strong> または <strong>TranslateGemma 4B · 4-bit</strong> が快適です。16GB 以上なら 7B〜8B クラスも余裕で動作します。まずは <a href="{tool_url}">MLX モデル診断ツール</a> でご自身の Mac の目安速度をご確認ください。</p>
""",
                "faqs": [
                    ("自分の Mac での実測速度は確認できますか？", "はい。ローカル翻訳にはモデル別の平均/最大 tok/s、TTFT、7 日間の速度推移グラフが標準搭載されています。"),
                ],
            },
            "ko": {
                "title": "8GB / 16GB / 32GB Apple Silicon Mac 추천 MLX 번역 모델 비교 | 로컬 번역",
                "h1": "8GB / 16GB / 32GB Mac에 가장 빠른 로컬 MLX 번역 모델 고르기",
                "desc": "Hy-MT2 1.8B(~1GB), TranslateGemma 4B, 7B–8B MLX 모델의 메모리 점유율과 속도를 Mac 사양별로 비교합니다.",
                "summary": "메모리 스왑 없이 쾌적하게 웹과 문서를 번역하는 Apple Silicon MLX 모델 선택 기준.",
                "body": """
      <p>8GB Mac에는 약 1.1GB의 <strong>Hy-MT2 1.8B · 4-bit</strong>가 가장 쾌적하며, 16GB 이상에서는 4B–8B MLX 모델까지 여유롭게 실행됩니다. <a href="{tool_url}">MLX 모델 계산기</a>에서 예상 속도를 먼저 확인해 보세요.</p>
""",
                "faqs": [
                    ("Hugging Face 커스텀 MLX 모델도 불러올 수 있나요?", "네, 기본 7종 큐레이션 모델 외에 Pro에서 원하는 호환 Hugging Face MLX 모델을 검색·가져오기할 수 있습니다."),
                ],
            },
            "de": {
                "title": "Beste lokale MLX-Übersetzungsmodelle für 8GB, 16GB & 32GB Macs (2026) | Lokale Übersetzung",
                "h1": "Die besten lokalen MLX-Übersetzungsmodelle für 8 GB, 16 GB & 32 GB Macs",
                "desc": "Vergleich von Hy-MT2 1.8B (~1 GB), TranslateGemma 4B und 7B–8B MLX-Modellen auf M1–M4 Macs nach RAM-Bedarf, TTFT und Tempo.",
                "summary": "Das ideale 4-Bit-MLX-Modell passend zum Unified Memory Ihres Apple Silicon Macs.",
                "body": """
      <p>Auf 8-GB-Macs sorgt <strong>Hy-MT2 1.8B · 4-bit</strong> (~1,1 GB) für flüssige Web-Übersetzungen ohne SSD-Swap; ab 16 GB laufen auch 4B- bis 8B-Modelle souverän. Prüfen Sie Ihre Hardware im <a href="{tool_url}">MLX-Modellrechner</a>.</p>
""",
                "faqs": [
                    ("Kann ich eigene Hugging-Face-MLX-Modelle importieren?", "Ja. Neben 7 kuratierten Modellen erlaubt LocalTranslate Pro den Import beliebiger kompatibler Hugging-Face-MLX-Modelle."),
                ],
            },
        },
    },
    {
        "slug": "free-bilingual-chrome-extension-ollama-deepseek",
        "ct": "g_chrome",
        "tool": "api-cost-calculator",
        "hero_img": "2_quick.webp",
        "locales": {
            "en": {
                "title": "Free Bilingual Chrome Extension for Ollama, LM Studio, DeepSeek & OpenAI | LocalTranslate",
                "h1": "Free Bilingual Chrome Extension for Ollama, LM Studio, DeepSeek & OpenAI",
                "desc": "Translate webpages bilingually into 49 languages on macOS, Windows, or Linux. Works zero-config with LocalTranslate on Mac or standalone with Ollama, LM Studio, DeepSeek, or any OpenAI-compatible API.",
                "summary": "Cross-platform Chrome bilingual extension with 4 curated styles, Option/Alt+A toggle, and custom OpenAI/Ollama engine support.",
                "body": """
      <p>Most bilingual browser extensions lock custom OpenAI, DeepSeek, or local Ollama endpoints behind a monthly paywall. The official <strong>LocalTranslate Chrome Extension</strong> gives you clean bilingual webpage reading across <strong>macOS, Windows, and Linux</strong>—completely free.</p>
      <h2>Two Ways to Use the Chrome Extension</h2>
      <ul>
        <li><strong>On Apple Silicon Mac (Zero-Config):</strong> Auto-connects to the LocalTranslate Mac app on <code>127.0.0.1:18081</code> for 100% offline MLX translation with zero API setup.</li>
        <li><strong>On Windows, Linux, or Any Mac (Standalone Custom API):</strong> Click the footer engine toggle inside the extension popup to switch to <strong>Custom API</strong> and point directly to <strong>Ollama</strong>, <strong>LM Studio</strong>, <strong>DeepSeek</strong>, <strong>OpenAI</strong>, or any OpenAI-compatible endpoint.</li>
      </ul>
      <h2>Built for Effortless Daily Reading</h2>
      <ul>
        <li><strong>49 target languages</strong> with bilingual side-by-side or translation-only modes.</li>
        <li><strong>4 curated typography styles</strong> that preserve code blocks, tables, and page layout cleanly.</li>
        <li><strong>Instant hotkey:</strong> Press <code>Alt+A</code> (<code>Option+A</code> on Mac) to toggle translations anytime, backed by a privacy-first hash-keyed local cache.</li>
      </ul>
      <p>Compare your potential annual API savings in our <a href="{tool_url}">Translation API Cost Calculator</a>.</p>
""",
                "faqs": [
                    ("Does the LocalTranslate Chrome extension work on Windows and Linux?", "Yes. Click the engine toggle in the extension footer to switch to Custom API and connect Ollama, LM Studio, DeepSeek, OpenAI, or any OpenAI-compatible server on Windows, Linux, or macOS."),
                    ("What is the keyboard shortcut to toggle bilingual translation?", "Press Alt+A on Windows/Linux or Option+A on macOS to switch bilingual or translation-only mode anytime."),
                ],
            },
            "zh-Hans": {
                "title": "免费双语 Chrome 翻译扩展：支持 Ollama / LM Studio / DeepSeek / OpenAI | 本地翻译",
                "h1": "全平台免费双语 Chrome 扩展：直连 Ollama、LM Studio、DeepSeek 与 OpenAI",
                "desc": "支持 macOS、Windows 与 Linux 的免费双语网页翻译扩展，覆盖 49 种语言与 4 套排版样式；Mac 上可零配置联动本地翻译，全平台也可独立接入 Ollama / DeepSeek / OpenAI 兼容接口。",
                "summary": "不锁自定义 API 付费墙，按 Alt+A 秒开 49 语种双语对照网页阅读。",
                "body": """
      <p>不少浏览器双语扩展会把自定义 OpenAI / DeepSeek / Ollama 接口锁进月度会员。<strong>本地翻译官方 Chrome 扩展</strong>面向 <strong>macOS / Windows / Linux 全平台免费开放</strong>，零门槛连接你自己的本地模型或任意 OpenAI 兼容 API。</p>
      <h2>两种使用模式，按需切换</h2>
      <ul>
        <li><strong>Apple Silicon Mac 零配置联动：</strong>默认自动连接本机 <code>127.0.0.1:18081</code> 的本地翻译客户端，直接享受 100% 离线 MLX 双语体验。</li>
        <li><strong>Windows / Linux / Mac 独立模式：</strong>点击扩展底部引擎开关切换至「自定义 API」，即可自由接入 <strong>Ollama、LM Studio、DeepSeek、OpenAI</strong> 或任意中转兼容接口。</li>
      </ul>
      <h2>阅读体验细节</h2>
      <ul>
        <li>支持 <strong>49 种语言</strong>、双语对照 / 仅译文双模式与 <strong>4 套精选译文样式</strong>，完整保护网页布局。</li>
        <li>快捷键 <code>Alt+A</code>（Mac 为 <code>Option+A</code>）一键开关，内置哈希本地缓存不重复消耗 Token。</li>
      </ul>
      <p>想算一下换用低成本/本地接口一年能省多少钱？试试 <a href="{tool_url}">翻译 API 省钱计算器</a>。</p>
""",
                "faqs": [
                    ("没有 Mac 也能在 Windows 上安装这个 Chrome 扩展吗？", "完全可以。Chrome 商店安装后在底部切到自定义 API，就能直连你电脑上的 Ollama、LM Studio 或 DeepSeek / OpenAI 接口。"),
                ],
            },
            "zh-Hant": {
                "title": "免費雙語 Chrome 翻譯擴充功能：支援 Ollama / LM Studio / DeepSeek / OpenAI | 本地翻譯",
                "h1": "跨平台免費雙語 Chrome 擴充功能（支援 Ollama / DeepSeek / OpenAI）",
                "desc": "macOS、Windows、Linux 皆可用，支援 49 種語言雙語對照與 4 套樣式，免付費解鎖自訂 OpenAI 相容介面。",
                "summary": "支援零設定連線 Mac 本地翻譯，亦可跨平台獨立接 Ollama、LM Studio 與 DeepSeek。",
                "body": """
      <p><strong>本地翻譯官方 Chrome 擴充功能</strong>在 Mac 上自動連線本機 MLX 引擎，在 Windows / Linux 上則可切換自訂 API 直連 Ollama、LM Studio、DeepSeek 或 OpenAI。按下 <code>Alt+A</code> 立即體驗 49 種語言雙語對照，並可用 <a href="{tool_url}">API 省錢計算機</a> 估算節省金額。</p>
""",
                "faqs": [
                    ("Windows 與 Linux 可以單獨使用嗎？", "可以，點擊擴充功能底部切換為自訂 API 即可獨立運作。"),
                ],
            },
            "ja": {
                "title": "無料バイリンガル Chrome 拡張：Ollama / LM Studio / DeepSeek / OpenAI 対応 | ローカル翻訳",
                "h1": "Ollama・LM Studio・DeepSeek 対応の無料バイリンガル Chrome 拡張機能",
                "desc": "macOS・Windows・Linux 対応。49 言語のバイリンガル翻訳を Alt+A で即切替。Mac 版ローカル翻訳とはゼロ設定で自動連携します。",
                "summary": "Mac 版との自動連携に加え、Windows/Linux でも Ollama や DeepSeek をそのまま使える Chrome 拡張。",
                "body": """
      <p>公式の <strong>LocalTranslate Chrome 拡張機能</strong>は、Apple Silicon Mac ではゼロ設定で本機 MLX サーバーと連携し、Windows・Linux でもフッターの切替から Ollama / LM Studio / DeepSeek / OpenAI に直接接続できます。年間節約額は <a href="{tool_url}">API 節約試算</a> で確認できます。</p>
""",
                "faqs": [
                    ("Windows や Linux でも使えますか？", "はい。カスタム API モードに切り替えることで OS を問わず利用できます。"),
                ],
            },
            "ko": {
                "title": "무료 이중언어 Chrome 확장: Ollama / LM Studio / DeepSeek / OpenAI 지원 | 로컬 번역",
                "h1": "Ollama · LM Studio · DeepSeek 지원하는 무료 이중언어 Chrome 확장 프로그램",
                "desc": "macOS, Windows, Linux 모두 지원. 49개 언어 이중언어 번역과 4가지 스타일, Alt+A 단축키를 무료로 사용하세요.",
                "summary": "Mac 앱과는 무설정 자동 연동, Windows/Linux에서는 커스텀 API로 단독 실행 가능한 Chrome 확장.",
                "body": """
      <p>공식 <strong>LocalTranslate Chrome 확장</strong>은 Mac 앱과 <code>127.0.0.1:18081</code>로 자동 연결되며, Windows/Linux에서는 하단 엔진 토글로 Ollama, LM Studio, DeepSeek, OpenAI를 바로 연결할 수 있습니다. <a href="{tool_url}">API 절감 계산기</a>로 예상 절약 비용을 확인해 보세요.</p>
""",
                "faqs": [
                    ("Windows에서도 단독 사용할 수 있나요?", "네, 확장 하단의 엔진 전환 버튼으로 커스텀 API 모드를 켜면 즉시 사용할 수 있습니다."),
                ],
            },
            "de": {
                "title": "Kostenlose zweisprachige Chrome-Erweiterung für Ollama, LM Studio & DeepSeek | Lokale Übersetzung",
                "h1": "Kostenlose zweisprachige Chrome-Erweiterung für Ollama, LM Studio, DeepSeek & OpenAI",
                "desc": "Übersetzen Sie Webseiten zweisprachig in 49 Sprachen unter macOS, Windows und Linux—ohne Abo-Zwang für eigene APIs.",
                "summary": "Zero-Config mit LocalTranslate auf dem Mac oder eigenständig mit Ollama, LM Studio & DeepSeek.",
                "body": """
      <p>Die offizielle <strong>LocalTranslate Chrome-Erweiterung</strong> verbindet sich auf dem Mac automatisch lokal und lässt sich unter Windows/Linux per Klick auf Custom API für Ollama, LM Studio, DeepSeek oder OpenAI umschalten. Berechnen Sie Ihre Ersparnis im <a href="{tool_url}">API-Sparrechner</a>.</p>
""",
                "faqs": [
                    ("Funktioniert die Chrome-Erweiterung auch unter Windows und Linux?", "Ja, über den Custom-API-Modus mit jedem OpenAI-kompatiblen Endpunkt."),
                ],
            },
        },
    },
    {
        "slug": "private-offline-translation-mac",
        "ct": "g_priv",
        "tool": "mac-mlx-calculator",
        "hero_img": "5_menubar.webp",
        "locales": {
            "en": {
                "title": "100% Private Offline Translation for Confidential Docs on Mac | LocalTranslate",
                "h1": "Private Offline Translation on Mac for Legal, Medical & Engineering Work",
                "desc": "Never paste confidential contracts, source code, or patient notes into cloud translators. Translate entirely inside Apple Silicon RAM with zero disk logging and zero cloud uploads.",
                "summary": "Keep sensitive text strictly in RAM—never written to disk, never sent to third-party servers.",
                "body": """
      <p>When working with NDA contracts, internal engineering specs, financial reports, or clinical notes, pasting text into Google Translate, DeepL Free, or cloud LLMs can violate company security policies. <strong>LocalTranslate</strong> eliminates data exfiltration risk by architecture.</p>
      <h2>Privacy Guarantees by Design</h2>
      <ul>
        <li><strong>RAM-only inference:</strong> Source text and translations live only in unified memory during generation and are discarded immediately—never written to disk and never sent to any external server.</li>
        <li><strong>Zero analytics on text:</strong> Only anonymized local timing and token count metrics are stored for your personal benchmark dashboard (with one-click reset).</li>
        <li><strong>Works completely air-gapped:</strong> After downloading an MLX model once, turn off Wi-Fi completely and continue translating in Quick Translate or Safari without interruption.</li>
      </ul>
      <p>Find the right offline model for your work Mac in our <a href="{tool_url}">Apple Silicon MLX Model Calculator</a>.</p>
""",
                "faqs": [
                    ("Does LocalTranslate store my translation history on disk or iCloud?", "No. Source text and translations are never written to disk or uploaded. iCloud sync only synchronizes lightweight preferences (port, active model choice, and anonymized token counts)."),
                    ("Can it work inside an air-gapped corporate network?", "Yes. Once your MLX model files are downloaded, translation requires zero outbound internet connectivity."),
                ],
            },
            "zh-Hans": {
                "title": "Mac 涉密文档与代码 100% 离线隐私翻译方案（不上传、不落盘）| 本地翻译",
                "h1": "涉密合同、代码与科研文档：如何在 Mac 上 100% 断网隐私翻译",
                "desc": "禁止把公司代码、合同或未公开论文贴进云端翻译？了解如何在 Apple Silicon Mac 内存内完成 100% 离线 MLX 翻译，原文译文不上传、不落盘。",
                "summary": "从架构层面杜绝泄密：推理全程在统一内存中完成，关闭 Wi-Fi 照常工作。",
                "body": """
      <p>处理保密协议（NDA）、内部架构文档、源码注释、财务报表或未发表论文时，把文字粘贴到云端翻译工具存在明显的数据外泄合规风险。<strong>本地翻译（LocalTranslate）</strong>从架构上彻底切断云端上传链路。</p>
      <h2>架构级隐私保护</h2>
      <ul>
        <li><strong>纯内存推理，不写硬盘：</strong>原文与译文仅在 Apple Silicon 统一内存中短暂处理，翻译结束即释放，不落盘、不回传任何服务器。</li>
        <li><strong>仅保留匿名性能计数：</strong>本地与 iCloud 仅同步端口、模型偏好及不含任何文本内容的耗时/Token 统计，且支持一键清空。</li>
        <li><strong>断网环境全功能可用：</strong>下载模型后彻底断开外网，仍可流畅使用内置快捷翻译窗口与 Safari 双语扩展。</li>
      </ul>
      <p>先在 <a href="{tool_url}">Apple Silicon MLX 模型计算器</a> 为你的办公 Mac 挑一款合适的离线模型。</p>
""",
                "faqs": [
                    ("iCloud 同步会同步我翻译过的文字记录吗？", "绝对不会。iCloud 仅同步端口、当前选中模型、下载源和匿名统计计数，永不同步翻译正文，也永不同步数 GB 的模型权重文件。"),
                ],
            },
            "zh-Hant": {
                "title": "Mac 機密文件 100% 離線隱私翻譯方案（不上傳、不寫入磁碟）| 本地翻譯",
                "h1": "機密合約、程式碼與研究文件：Mac 100% 斷網離線隱私翻譯",
                "desc": "原文與譯文全程於 Apple Silicon 記憶體內處理，不上傳雲端、不寫入磁碟，徹底符合企業保密需求。",
                "summary": "關閉網路照常翻譯，從架構層面守住敏感資料安全。",
                "body": """
      <p><strong>本地翻譯（LocalTranslate）</strong>所有推論均於本機統一記憶體完成，結束即釋放且永不寫入磁碟或上傳伺服器。使用 <a href="{tool_url}">MLX 模型計算機</a>挑選最適合辦公 Mac 的離線模型。</p>
""",
                "faqs": [
                    ("翻譯內容會留存在本機歷史紀錄或 iCloud 嗎？", "不會，原文與譯文皆不落盤亦不上傳。"),
                ],
            },
            "ja": {
                "title": "社外秘文書・コード向け Mac 完全オフライン秘密厳守翻訳 | ローカル翻訳",
                "h1": "機密文書・ソースコードを Mac 上で完全オフライン翻訳する方法",
                "desc": "クラウド翻訳への貼り付けが禁止された契約書や開発ドキュメントを、ディスク保存なし・外部送信ゼロの Apple Silicon MLX で安全に翻訳します。",
                "summary": "原文も訳文もメモリ上のみで処理し、Wi-Fi オフ環境でも動作するプライバシー設計。",
                "body": """
      <p>NDA 対象資料や社内コードをクラウド翻訳へ送信するリスクをゼロにするには、オンデバイス推論が最も確実です。<strong>ローカル翻訳</strong>はメモリ内推論・ディスク非保存・外部送信ゼロを徹底しています。機種に合うモデルは <a href="{tool_url}">MLX モデル診断ツール</a> で確認できます。</p>
""",
                "faqs": [
                    ("翻訳テキストは iCloud に同期されますか？", "いいえ。同期されるのはポート番号や選択モデルなどの軽量設定と匿名統計のみです。"),
                ],
            },
            "ko": {
                "title": "기밀 문서 · 코드용 Mac 100% 오프라인 보안 번역 가이드 | 로컬 번역",
                "h1": "기밀 계약서·코드·논문을 Mac에서 100% 오프라인 보안 번역하는 방법",
                "desc": "외부 서버 전송이나 디스크 저장 없이 Apple Silicon 메모리 안에서만 번역하는 보안 중심 워크플로우.",
                "summary": "원문과 번역문이 디스크에 기록되거나 클라우드로 전송되지 않는 오프라인 설계.",
                "body": """
      <p><strong>로컬 번역(LocalTranslate)</strong>은 번역 텍스트를 메모리 내에서만 처리한 뒤 즉시 폐기하며 어떤 서버에도 전송하지 않습니다. <a href="{tool_url}">MLX 모델 계산기</a>에서 업무용 Mac에 맞는 모델을 찾아보세요.</p>
""",
                "faqs": [
                    ("번역 내용이 iCloud나 디스크에 저장되나요?", "아니요. 텍스트는 절대 저장되거나 업로드되지 않습니다."),
                ],
            },
            "de": {
                "title": "100% private Offline-Übersetzung für vertrauliche Dokumente auf dem Mac | Lokale Übersetzung",
                "h1": "Vertrauliche Dokumente & Code 100% offline auf dem Mac übersetzen",
                "desc": "Übersetzen Sie NDA-Verträge, Quellcode und interne Berichte komplett im Apple-Silicon-RAM—ohne Cloud-Upload und ohne Speicherung auf der Festplatte.",
                "summary": "Datenschutz durch Architektur: Reine RAM-Inferenz, kein Disk-Logging, funktioniert ohne Internet.",
                "body": """
      <p>Mit <strong>LocalTranslate</strong> verlassen vertrauliche Texte Ihren Mac niemals—sie werden ausschließlich im RAM verarbeitet und nicht gespeichert. Prüfen Sie im <a href="{tool_url}">MLX-Modellrechner</a> das passende Modell für Ihren Arbeits-Mac.</p>
""",
                "faqs": [
                    ("Werden meine übersetzten Texte in iCloud synchronisiert?", "Nein. iCloud synchronisiert nur Einstellungen wie Port, Modellauswahl und anonyme Zähler—niemals Textinhalte."),
                ],
            },
        },
    },
    {
        "slug": "local-openai-compatible-translation-server-mac",
        "ct": "g_api",
        "tool": "api-cost-calculator",
        "hero_img": "6_templates.webp",
        "locales": {
            "en": {
                "title": "Stop Paying DeepL & OpenAI API Bills: Local OpenAI Translation Server on Mac | LocalTranslate",
                "h1": "Run a Local OpenAI-Compatible Translation Server on Mac (Zero API Bills)",
                "desc": "Replace recurring DeepL Pro and OpenAI token bills with a lightweight localhost OpenAI-compatible server (127.0.0.1:18081) powered by Apple MLX, custom prompt templates, and live throughput telemetry.",
                "summary": "Drop-in localhost /v1/chat/completions server with custom port, prompt templates, and 18,888 free daily tokens.",
                "body": """
      <p>If you read international docs, academic papers, or developer feeds every day, paying per-character DeepL API or per-token OpenAI bills quickly turns into a recurring tax. On an Apple Silicon Mac, you already own the GPU compute needed to translate locally at zero marginal cost.</p>
      <h2>What LocalTranslate's Local Gateway Includes</h2>
      <ul>
        <li><strong>Standard OpenAI endpoint:</strong> <code>POST http://127.0.0.1:18081/v1/chat/completions</code> (customizable port <code>1024–65535</code>) compatible with browser extensions, CLI scripts, Raycast, Bob, and IDE plugins.</li>
        <li><strong>Prompt templates &amp; stop sequences:</strong> Customize system prompts for domain-specific terminology (Pro) and avoid chatty LLM preambles.</li>
        <li><strong>Menu bar control &amp; live metrics:</strong> Toggle the server, watch remaining daily free tokens (18,888/day Free, Unlimited Pro), and inspect real 15-minute active throughput charts.</li>
      </ul>
      <p>Estimate your exact annual cloud savings in 3 seconds using our <a href="{tool_url}">Translation API Cost Savings Calculator</a>.</p>
""",
                "faqs": [
                    ("Can I call LocalTranslate's localhost endpoint from scripts or Raycast?", "Yes. Any tool supporting the standard OpenAI /v1/chat/completions JSON schema can point to http://127.0.0.1:18081/v1/chat/completions with model local-translate."),
                    ("Does LocalTranslate start automatically when I log into my Mac?", "Yes. You can enable Launch at Login directly from the menu bar utility so your local translation server is always ready."),
                ],
            },
            "zh-Hans": {
                "title": "告别 DeepL / OpenAI API 账单：在 Mac 搭建本机 OpenAI 兼容翻译服务 | 本地翻译",
                "h1": "告别云端按量账单：在 Mac 搭建本机 OpenAI 兼容翻译服务",
                "desc": "用 Apple Silicon 本机 MLX 引擎替代按字符/Token 收费的 DeepL 与 OpenAI API，支持自定义端口、提示词模板、停止词与 15 分钟实时吞吐监控。",
                "summary": "一键开启 127.0.0.1:18081 标准 /v1/chat/completions 接口，服务浏览器扩展、脚本与效率工具。",
                "body": """
      <p>高频阅读外文资料、刷 X/Reddit 或开发文档时，DeepL Pro 和云端大模型 API 每月都会产生持续费用。其实你的 Apple Silicon Mac 本身就具备强大的本地推理算力，完全可以零边际成本承接日常翻译。</p>
      <h2>本地翻译网关核心能力</h2>
      <ul>
        <li><strong>标准 OpenAI 兼容接口：</strong><code>POST http://127.0.0.1:18081/v1/chat/completions</code>（端口可改 <code>1024–65535</code>），兼容主流浏览器翻译插件、Raycast、Bob、Pot 与命令行脚本。</li>
        <li><strong>自定义提示词模板与停止词：</strong>Pro 版支持按技术领域定制翻译提示词，杜绝大模型多余寒暄，直出干净译文。</li>
        <li><strong>菜单栏常驻与吞吐监控：</strong>支持开机自启、一键启停服务、查看每日免费额度（18,888 Token/天，Pro 不限量）与 15 分钟实时吞吐图。</li>
      </ul>
      <p>立即打开 <a href="{tool_url}">云端翻译 API 省钱计算器</a> 测算每年能省下的费用。</p>
""",
                "faqs": [
                    ("除了浏览器插件，脚本或 Raycast / Bob 也能调用吗？", "可以。只要客户端支持标准 OpenAI /v1/chat/completions 协议，填入本机地址与模型名 local-translate 即可直接调用。"),
                ],
            },
            "zh-Hant": {
                "title": "告別 DeepL / OpenAI API 帳單：在 Mac 架設本機 OpenAI 相容翻譯服務 | 本地翻譯",
                "h1": "告別雲端按量計費：Mac 本機 OpenAI 相容翻譯服務指南",
                "desc": "以 Apple Silicon 本機 MLX 引擎提供 127.0.0.1:18081 標準介面，支援自訂提示詞模板與開機自動啟動。",
                "summary": "一鍵啟用本機 /v1/chat/completions 閘道，替瀏覽器與效率工具省下年度 API 支出。",
                "body": """
      <p>透過 <strong>本地翻譯</strong>啟動 <code>http://127.0.0.1:18081/v1/chat/completions</code>，任何支援 OpenAI 格式的外掛與腳本皆可免帳單呼叫本機 MLX 模型。立即使用 <a href="{tool_url}">API 省錢計算機</a>估算節省金額。</p>
""",
                "faqs": [
                    ("支援開機自動啟動本機服務嗎？", "支援，可於選單列直接開啟 Launch at Login。"),
                ],
            },
            "ja": {
                "title": "DeepL・OpenAI API 課金ゼロへ：Mac ローカル OpenAI 互換翻訳サーバー | ローカル翻訳",
                "h1": "Mac でローカル OpenAI 互換翻訳サーバーを動かす（API 課金ゼロ）",
                "desc": "127.0.0.1:18081 の標準 /v1/chat/completions エンドポイント、カスタムプロンプト、ログイン時自動起動でクラウド翻訳コストを削減。",
                "summary": "ブラウザ拡張・Raycast・スクリプトからそのまま叩ける Mac ローカル翻訳ゲートウェイ。",
                "body": """
      <p><strong>ローカル翻訳</strong>のローカルゲートウェイ（<code>http://127.0.0.1:18081/v1/chat/completions</code>）は、ブラウザ拡張だけでなく Raycast や独自スクリプトからも標準 OpenAI 形式で呼び出せます。節約額は <a href="{tool_url}">API 節約シミュレーター</a> で試算できます。</p>
""",
                "faqs": [
                    ("Mac 起動時に自動でローカルサーバーを立ち上げられますか？", "はい。メニューバーからログイン時起動をオンにできます。"),
                ],
            },
            "ko": {
                "title": "DeepL · OpenAI API 비용 절감: Mac 로컬 OpenAI 호환 번역 서버 | 로컬 번역",
                "h1": "Mac에서 로컬 OpenAI 호환 번역 서버 실행하기 (클라우드 API 요금 0원)",
                "desc": "127.0.0.1:18081 표준 /v1/chat/completions 엔드포인트와 커스텀 프롬프트 템플릿으로 반복되는 클라우드 번역 API 요금을 줄이세요.",
                "summary": "브라우저 확장, Raycast, 스크립트와 바로 연동되는 Apple Silicon 로컬 번역 게이트웨이.",
                "body": """
      <p><strong>로컬 번역</strong>은 <code>http://127.0.0.1:18081/v1/chat/completions</code> 표준 OpenAI 호환 API를 제공해 확장 프로그램과 개발 스크립트 모두에서 클라우드 요금 없이 사용할 수 있습니다. <a href="{tool_url}">API 절감 계산기</a>로 절약액을 확인하세요.</p>
""",
                "faqs": [
                    ("Mac 로그인 시 자동으로 시작할 수 있나요?", "네, 메뉴 막대에서 로그인 시 자동 실행을 켤 수 있습니다."),
                ],
            },
            "de": {
                "title": "DeepL & OpenAI API-Kosten sparen: Lokaler OpenAI-Übersetzungsserver auf dem Mac | Lokale Übersetzung",
                "h1": "Lokalen OpenAI-kompatiblen Übersetzungsserver auf dem Mac betreiben",
                "desc": "Ersetzen Sie laufende DeepL- und OpenAI-Token-Rechnungen durch einen lokalen MLX-Endpunkt auf 127.0.0.1:18081 mit eigenen Prompt-Vorlagen.",
                "summary": "Standard-Endpunkt /v1/chat/completions für Browser-Plugins, Raycast und eigene Skripte.",
                "body": """
      <p><strong>LocalTranslate</strong> stellt unter <code>http://127.0.0.1:18081/v1/chat/completions</code> eine standardkonforme OpenAI-Schnittstelle bereit—ideal für Browser-Plugins und Skripte. Prüfen Sie Ihre Ersparnis im <a href="{tool_url}">API-Sparrechner</a>.</p>
""",
                "faqs": [
                    ("Startet der lokale Server automatisch beim Anmelden?", "Ja, Launch at Login lässt sich direkt über die Menüleiste aktivieren."),
                ],
            },
        },
    },
]
