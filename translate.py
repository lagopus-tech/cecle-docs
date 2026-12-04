import os
import re
import sys
import time
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

# ================== 🌟 业务员核心配置区域 ==================
# 1. 选择当前调用的翻译大模型引擎：输入 "qwen" 或 "deepseek"
ACTIVE_PROVIDER = "qwen"

# 2. 各服务商具体配置表（已接入阿里云 DashScope OpenAI 兼容接口与 DeepSeek 官方接口）
PROVIDER_CONFIGS = {
    "qwen": {
        "api_key": os.environ.get("QWEN_API_KEY") or os.environ.get("LLM_API_KEY"),
        "api_url": "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
        "model": "qwen-flash",  # 千问 Flash 模型（高性价比、极致速度、适合大规模翻译）
    },
    "deepseek": {
        "api_key": os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("LLM_API_KEY"),
        "api_url": "https://api.deepseek.com/v1/chat/completions",
        "model": "deepseek-chat",  # DeepSeek-V3 模型
    }
}

# 提取当前激活的服务商配置
current_config = PROVIDER_CONFIGS.get(ACTIVE_PROVIDER, PROVIDER_CONFIGS["qwen"])
API_KEY = current_config["api_key"]
API_URL = current_config["api_url"]
MODEL = current_config["model"]

# 3. 你的 Shopify 官网主域名 (🌟请改成你们机械站的实际域名，不要带 https:// 和末尾斜杠)
SHOPIFY_DOMAIN = "cecle.net"

# 4. Shopify Markets 小语言路径映射表（对应你在 Shopify 后台 Market 开启的语言子目录）
SHOPIFY_LANG_MAPPING = {
    'zh': 'zh',      # 简体中文 -> www.cecle.net/zh/
    'es': 'es',      # 西班牙语 -> www.cecle.net/es/
    'fr': 'fr',      # 法语
    'pt': 'pt',      # 葡萄牙语
    'ar': 'ar',      # 阿拉伯语
    'id': 'id',      # 印尼语
    'vi': 'vi',      # 越南语
    'th': 'th',      # 泰语
    'pl': 'pl',      # 波兰语
    'de': 'de',      # 德语
    'ru': 'ru',      # 俄语
    'tr': 'tr',      # 土耳其语
    'it': 'it'       # 意大利语
}
# ==========================================================

# 定义 13 种目标语言全称
LANGUAGES = {
    'zh': 'Simplified Chinese',
    'es': 'Spanish',
    'fr': 'French',
    'pt': 'Brazilian Portuguese',
    'ar': 'Arabic',
    'id': 'Indonesian',
    'vi': 'Vietnamese',
    'th': 'Thai',
    'pl': 'Polish',
    'de': 'German',
    'ru': 'Russian',
    'tr': 'Turkish',
    'it': 'Italian'
}

# ================== 🌟 分批限流配置（防止 6 小时超时）==================
# 单次运行的时间预算（分钟）。到点就干净退出，让 workflow 正常提交已完成的文件。
MAX_RUNTIME_MIN = float(os.environ.get("MAX_RUNTIME_MIN", "40") or 40)
# 单次运行最多处理几篇英文源（0 = 不限，只按时间预算卡）
MAX_FILES_PER_RUN = int(os.environ.get("MAX_FILES", "0") or 0)
# 单篇源文件大小上限（字节），超过的跳过，避免上下文过长被截断
MAX_FILE_BYTES = int(os.environ.get("MAX_FILE_BYTES", "200000") or 200000)
# 输出 token 上限（防止长文被截断）
MAX_OUTPUT_TOKENS = int(os.environ.get("MAX_OUTPUT_TOKENS", "8192") or 8192)
# 网络超时（秒）与重试次数
REQUEST_TIMEOUT = int(os.environ.get("REQUEST_TIMEOUT", "300") or 300)
RETRY_TIMES = int(os.environ.get("RETRY_TIMES", "3") or 3)
# 单次请求的最大字符数：超过就按段落切开分块翻译，避免长文被输出上限截断
CHUNK_CHARS = int(os.environ.get("CHUNK_CHARS", "16000") or 16000)
# 并发线程数：同一篇文档的多种语言并行翻（1 = 原来的顺序翻）。
# 2026-12-03 加：单条平均 28 秒，13 语顺序翻要 6 分钟/篇；4 并发后约 1.5 分钟/篇。
WORKERS = max(1, int(os.environ.get("WORKERS", "4") or 4))
# =====================================================================


def localize_shopify_links(markdown_content, lang_code):
    """
    【核心路由后处理】强制将 Markdown 中的英文官网链接转换为对应小语言站链接
    例如: https://www.cecle.net/products/abc -> https://www.cecle.net/es/products/abc
    """
    if not SHOPIFY_DOMAIN:
        return markdown_content

    lang_path = SHOPIFY_LANG_MAPPING.get(lang_code, lang_code)

    # 正则匹配形如 http://域名/ 或 https://域名/ 的结构
    pattern = rf'(https?://(?:www\.)?{re.escape(SHOPIFY_DOMAIN)}/)'

    def replace_match(match):
        full_match = match.group(0)
        start_idx = match.end()
        # 双重保险：检查后面是不是已经跟着当前的语言路径了，防止重复注入变成 /es/es/
        if markdown_content[start_idx:start_idx + len(lang_path) + 1] == f"{lang_path}/":
            return full_match
        return f"{full_match}{lang_path}/"

    return re.sub(pattern, replace_match, markdown_content)


def translate_text_via_llm(text, target_lang, part_info=None):
    """返回 (译文, finish_reason)；失败返回 (None, None)"""
    if not API_KEY or API_KEY in ["YOUR_DEEPSEEK_API_KEY_HERE", "YOUR_QWEN_API_KEY_HERE"]:
        print(f"提示: 未检测到有效的 API Key ({ACTIVE_PROVIDER.upper()})，跳过实际翻译。")
        return None, None

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # 针对包装与食品机械行业的终极工业级 Prompt
    prompt = (
        f"You are an expert technical translator specializing in packaging machinery and food processing industries. "
        f"Translate the following Markdown document into {target_lang}.\n\n"
        f"CRITICAL RULES:\n"
        f"1. Preserve ALL Markdown syntax, HTML tags, image tags (![alt](url)), and code blocks EXACTLY.\n"
        f"2. DO NOT translate or modify ANY URL links, paths, or image sources within parentheses (e.g., in [text](url), ONLY translate the 'text', NEVER touch the 'url').\n"
        f"3. Maintain all technical specifications, metrics, numbers, and units (e.g., '304 stainless steel', 'V', 'Hz', 'kW', 'pcs/min') precisely as in the original.\n"
        f"4. Output ONLY the raw translated Markdown content. Do not include any explanations, introductions, or pleasantries."
    )
    if part_info:
        prompt += (
            f"\n5. This text is PART {part_info[0]} of {part_info[1]} of one longer document. "
            f"Translate ONLY this part, keep the exact same structure, and do NOT add any part number, "
            f"extra heading, wrapping code fence, or commentary."
        )

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": text}
        ],
        "temperature": 0.1,  # 极低的随机性，确保翻译极其严谨、工业化
        "max_tokens": MAX_OUTPUT_TOKENS,
    }

    for attempt in range(1, RETRY_TIMES + 1):
        try:
            response = requests.post(API_URL, json=data, headers=headers, timeout=REQUEST_TIMEOUT)
            if response.status_code == 200:
                payload = response.json()
                choice = payload['choices'][0]
                content = choice['message']['content']
                return content, choice.get('finish_reason')
            if response.status_code in (429, 500, 502, 503, 504):
                wait = 10 * attempt
                print(f"    [RETRY {attempt}/{RETRY_TIMES}] HTTP {response.status_code}，{wait}s 后重试")
                time.sleep(wait)
                continue
            print(f"    [FAIL] 状态码: {response.status_code}, 错误信息: {response.text[:200]}")
            return None, None
        except Exception as e:
            print(f"    [RETRY {attempt}/{RETRY_TIMES}] 网络请求异常: {e}")
            time.sleep(10 * attempt)

    return None, None


def split_chunks(content, limit=None):
    """把长文按空行切开（代码块内不切），保证拼回去与原文逐行一致。"""
    limit = limit or CHUNK_CHARS
    if len(content) <= limit:
        return [content]

    lines = content.split('\n')
    chunks, cur, size, in_fence = [], [], 0, False
    for ln in lines:
        stripped = ln.lstrip()
        if stripped.startswith('```') or stripped.startswith('~~~'):
            in_fence = not in_fence
        cur.append(ln)
        size += len(ln) + 1
        # 到量之后，在一个空行处断开（不在代码块里断）
        if size >= limit and not in_fence and (ln.strip() == '' or size > limit * 1.6):
            chunks.append('\n'.join(cur))
            cur, size = [], 0
    if cur:
        chunks.append('\n'.join(cur))

    # 尾巴太短就并进上一块，少一次调用
    if len(chunks) > 1 and len(chunks[-1]) < limit * 0.25:
        chunks[-2] = chunks[-2] + '\n' + chunks[-1]
        chunks.pop()
    return chunks


def strip_wrapping_fence(text, source):
    """模型偶尔会把整段结果包进 ``` 里；源文件本身没有就剥掉。"""
    if source.lstrip().startswith('```'):
        return text
    s = text.strip()
    if s.startswith('```') and s.endswith('```'):
        body = s.split('\n', 1)[1] if '\n' in s else ''
        body = body.rsplit('```', 1)[0]
        return body.strip('\n')
    return text


# 被输出上限截断时，最多二分几层（16000→8000→4000→2000 字符）
SPLIT_DEPTH = int(os.environ.get("SPLIT_DEPTH", "3") or 3)
# 再往下切就没意义的下限（字符）
MIN_CHUNK_CHARS = int(os.environ.get("MIN_CHUNK_CHARS", "1200") or 1200)


def _translate_block(text, target_lang, part_info=None, depth=0):
    """翻一块文本；若因输出 token 上限被截断，就把这块二分后逐块重翻。

    2026-12-04 加：泰语这类「输出比源文长很多」的语言，16000 字符的块翻出来会超过
    8192 token 上限（finish_reason=length），老逻辑是直接放弃 —— 结果 17 篇的泰语
    永远翻不出来。改成二分重试后能正常补上。
    """
    out, finish = translate_text_via_llm(text, target_lang, part_info=part_info)
    if not out:
        return None, "调用失败"
    if finish != "length":
        return out, None

    if depth >= SPLIT_DEPTH or len(text) <= MIN_CHUNK_CHARS:
        return None, "输出被截断"

    sub = split_chunks(text, max(len(text) // 2, MIN_CHUNK_CHARS))
    if len(sub) < 2:
        return None, "输出被截断"

    print(f"    [SPLIT {depth + 1}] 被截断，切成 {len(sub)} 小块重翻 ({len(text)} 字符)", flush=True)
    pieces = []
    for i, c in enumerate(sub, 1):
        t, err = _translate_block(c, target_lang, (i, len(sub)), depth + 1)
        if t is None:
            return None, f"第 {i}/{len(sub)} 小块{err}"
        pieces.append(strip_wrapping_fence(t, c))
    return '\n'.join(pieces), None


def translate_document(content, target_lang):
    """长文自动分块；返回 (译文, 失败原因)"""
    chunks = split_chunks(content)
    if len(chunks) == 1:
        out, err = _translate_block(content, target_lang)
        if out is None:
            return None, err
        return strip_wrapping_fence(out, content), None

    parts = []
    for idx, chunk in enumerate(chunks, 1):
        out, err = _translate_block(chunk, target_lang, (idx, len(chunks)))
        if out is None:
            return None, f"第 {idx}/{len(chunks)} 块{err}"
        parts.append(strip_wrapping_fence(out, chunk))
    return '\n'.join(parts), None


def last_commit_times(docs_dir):
    """一次性取回 docs 下每个文件最后一次提交时间，用于「新的先翻」。"""
    try:
        out = subprocess.run(
            ['git', 'log', '--name-only', '--format=@%ct', '--', docs_dir],
            capture_output=True, text=True, timeout=180
        ).stdout
    except Exception as e:
        print(f"[WARN] 读取 git 历史失败（将按路径排序）: {e}")
        return {}

    times, current = {}, 0
    for line in out.splitlines():
        if line.startswith('@'):
            try:
                current = int(line[1:])
            except ValueError:
                current = 0
        elif line.strip():
            times.setdefault(os.path.normpath(line.strip()), current)
    return times


def collect_pending(docs_dir):
    """返回 [(英文源路径, [缺失的语言代码...]), ...]，按最近改动倒序。"""
    sources = []
    for root, dirs, files in os.walk(docs_dir):
        dirs[:] = [d for d in dirs if d not in ('.git', 'site', '.cache')]
        for f in files:
            if not f.endswith('.md'):
                continue
            parts = f.split('.')
            # 排除已经生成过的小语种文件（如 index.zh.md）
            if len(parts) >= 3 and parts[-2] in LANGUAGES:
                continue
            sources.append(os.path.normpath(os.path.join(root, f)))

    times = last_commit_times(docs_dir)
    pending = []
    for src in sources:
        base = src[:-3]  # 去掉 .md
        missing = [lg for lg in LANGUAGES if not os.path.exists(f"{base}.{lg}.md")]
        if missing:
            pending.append((src, missing))

    # 最近改动过的排最前：新上架的产品先上小语种页面
    pending.sort(key=lambda x: -times.get(os.path.normpath(x[0]), 0))
    return pending


def read_source(path):
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:3] == b'\xef\xbb\xbf':
        raw = raw[3:]
    return raw.decode('utf-8', 'replace').replace('\r\n', '\n')


def write_step_summary(lines):
    """把本次结果写进 Actions 运行摘要，点开 run 就能看到，不用翻日志。"""
    path = os.environ.get('GITHUB_STEP_SUMMARY')
    if not path:
        return
    try:
        with open(path, 'a', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
    except Exception as e:
        print(f"[WARN] 写运行摘要失败: {e}")


def main():
    docs_dir = "docs"
    if not os.path.exists(docs_dir):
        print("错误：未找到 docs 文件夹，请确认路径是否正确。")
        return 1

    dry_run = '--dry-run' in sys.argv
    limit = None
    for arg in sys.argv:
        if arg.startswith('--limit='):
            try:
                limit = int(arg.split('=', 1)[1])
            except ValueError:
                pass

    print(f"🌟 引擎: {ACTIVE_PROVIDER.upper()} - {MODEL}")
    pending = collect_pending(docs_dir)
    total_missing = sum(len(l) for _, l in pending)
    print(f"📋 待翻译英文源 {len(pending)} 篇 / 待生成译文 {total_missing} 条")
    print(f"⏱  单次预算 {MAX_RUNTIME_MIN:g} 分钟"
          + (f" / 最多 {MAX_FILES_PER_RUN} 篇" if MAX_FILES_PER_RUN else "")
          + f" / {WORKERS} 并发")

    if dry_run:
        print("\n--- 本次会按顺序处理（前 20 篇）---")
        for i, (p, langs) in enumerate(pending[:20], 1):
            print(f"{i:3d}. {p.replace(os.sep, '/')}  缺 {len(langs)} 语")
        if len(pending) > 20:
            print(f"     ... 其余 {len(pending) - 20} 篇")
        print(f"\n合计需要约 {total_missing} 次 API 调用。")
        return 0

    if limit:
        pending = pending[:limit]

    if not API_KEY:
        print("[FATAL] 未配置 API Key，退出。")
        return 1

    start = time.time()
    budget = MAX_RUNTIME_MIN * 60
    done = 0
    files_done = 0
    failed = []
    stop_reason = ""

    for src, langs in pending:
        if MAX_FILES_PER_RUN and files_done >= MAX_FILES_PER_RUN:
            stop_reason = f"已达单次篇数上限 {MAX_FILES_PER_RUN} 篇"
            break
        if time.time() - start > budget:
            stop_reason = f"已达单次时间预算 {MAX_RUNTIME_MIN:g} 分钟"
            break

        size = os.path.getsize(src)
        if size > MAX_FILE_BYTES:
            print(f"[SKIP] 文件过大 ({size}B > {MAX_FILE_BYTES}B): {src}")
            failed.append((src, "文件过大"))
            continue

        try:
            content = read_source(src)
        except Exception as e:
            print(f"[SKIP] 读取失败 {src}: {e}")
            failed.append((src, "读取失败"))
            continue

        files_done += 1
        print(f"\n🚀 [{files_done}] {src.replace(os.sep, '/')}  （缺 {len(langs)} 语, {size}B）", flush=True)

        def work(lang_code, _src=src, _content=content):
            """翻一篇文档的一个语种。返回 (lang_code, 耗时, 错误信息或 None)。"""
            if time.time() - start > budget:
                return (lang_code, 0, "__BUDGET__")
            lang_name = LANGUAGES[lang_code]
            target = f"{_src[:-3]}.{lang_code}.md"
            t0 = time.time()
            translated, err = translate_document(_content, lang_name)
            cost = time.time() - t0
            if not translated:
                return (lang_code, cost, f"失败 ({cost:.0f}s) - {err}")
            ratio = len(translated) / max(len(_content), 1)
            if ratio < 0.30:
                return (lang_code, cost, f"疑似残缺 ({ratio:.0%})，跳过不写入")
            final_content = localize_shopify_links(translated, lang_code)
            with open(target, "w", encoding="utf-8") as f_out:
                f_out.write(final_content)
            return (lang_code, cost, None)

        if WORKERS <= 1 or len(langs) == 1:
            results = [work(lc) for lc in langs]
        else:
            results = []
            with ThreadPoolExecutor(max_workers=min(WORKERS, len(langs))) as ex:
                futs = [ex.submit(work, lc) for lc in langs]
                for fut in as_completed(futs):
                    results.append(fut.result())

        for lang_code, cost, err in results:
            if err == "__BUDGET__":
                stop_reason = f"已达单次时间预算 {MAX_RUNTIME_MIN:g} 分钟"
            elif err is None:
                done += 1
                print(f"  -> {LANGUAGES[lang_code]} ok ({cost:.0f}s)", flush=True)
            else:
                print(f"  -> {LANGUAGES[lang_code]} {err}", flush=True)
                failed.append((src, LANGUAGES[lang_code] + " " + err))

        if stop_reason:
            break

    elapsed = (time.time() - start) / 60
    remain = max(total_missing - done, 0)
    print("\n" + "=" * 56)
    print(f"本次完成 {done} 条译文 / {files_done} 篇，用时 {elapsed:.1f} 分钟")
    if stop_reason:
        print(f"提前收工原因：{stop_reason}（下次运行自动接着做）")
    if failed:
        print(f"未完成 {len(failed)} 项：")
        for p, why in failed[:10]:
            print(f"  - {p.replace(os.sep, '/')}  [{why}]")
        if len(failed) > 10:
            print(f"  ... 其余 {len(failed) - 10} 项")
    print(f"队列里还剩约 {remain} 条，下一次运行继续。")
    print("=" * 56)

    # 写进 Actions 运行摘要（点开 run 第一屏就能看到进度）
    lines = [
        "## 本次翻译",
        "",
        f"- 完成：**{done} 条**译文（{files_done} 篇）",
        f"- 用时：{elapsed:.1f} 分钟",
        f"- 队列剩余：**{remain} 条**（全站共 {total_missing} 条欠账）",
    ]
    if stop_reason:
        lines.append(f"- 收工原因：{stop_reason}，下次运行自动接上")
    if failed:
        lines.append(f"- 未完成 {len(failed)} 项，详见日志")
    lines += ["", "> 下一批由定时任务自动触发，无需手动操作。"]
    write_step_summary(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
