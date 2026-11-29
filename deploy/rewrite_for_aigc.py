# -*- coding: utf-8 -*-
"""重写摘要、Abstract、6.1、6.2，降低模板感并补充具体数据。"""
from pathlib import Path

from docx import Document

DOC = Path(r"E:\基于python的轻量化web小说平台\基于Python的轻量级网络文学平台的设计与实现.docx")

ABSTRACT_CN = [
    "自建阅读站点常见两个短板：内容缺人管，付费内容一抓就全走。商业平台当然不缺这些能力，"
    "但推荐、支付、审核集群叠在一起，运维成本对个人和社团来说太高。",
    "本文在单应用、单数据库的条件下做了一个覆盖创作、审核、阅读、付费与治理的平台。"
    "前端用 Vue 3 与 Element Plus，后端用 Python 与 FastAPI，数据存 MySQL 8.0，"
    "共 23 张表、83 个接口路径、24 个页面。数据库账号只给增删改查权限，建表用独立脚本。",
    "读者端做完了首页聚合、书库检索、按章阅读、书架与进度、书评、段落评论、付费购买与个人中心；"
    "作者端完成作品管理、章节粘贴导入与自动分章、提交审核；"
    "管理端覆盖书籍与章节审核、间贴审核、举报处理、敏感词库、用户与订单管理。",
    "设计上有三处判断值得说明。审核被拆成“内容审核”和“上架审核”两段，"
    "因为合规判断和运营排期本来就不是一回事；"
    "前台可见性收敛成模型上的一个属性，此前的写法把同一个条件散在十几处，改一次漏三处；"
    "章节先审后发，间贴先发后审——章节是正式内容必须把关，间贴每句都等审核评论区就死了。",
    "保护与治理方面：付费正文由服务端控制下发，未购买时只返回锁定标记，正文为空；"
    "已购正文嵌入零宽字符水印用于溯源；响应禁止缓存；同一账号读正文限每分钟 40 章。"
    "敏感词分直接拦截与转人工两级，匹配前剥离空白和分隔符，"
    "所以“加-微-信”这种写法同样会被拦下。接口按认证 6 次、正文 30 次、写操作 20 次、"
    "普通读取 150 次的档位限流，并拒绝明显是脚本的客户端。",
    "测试写了 68 个接口用例，跑在独立测试库上，每次从建表脚本重建，全部通过。"
    "系统也有明显不足：限流状态在进程内存里，只能单实例；搜索是模糊匹配，数据量一大就慢；"
    "充值走人工确认，没有接真实支付。这些在第 6 章展开。",
    "关键词：轻量化平台；FastAPI；Vue.js；MySQL；内容审核；付费阅读；段落评论；访问限流",
]

ABSTRACT_EN = [
    "Self-hosted reading sites usually fail in two places: nobody governs the content, and paid "
    "chapters can be scraped in one pass. Commercial platforms solve both, but recommendation, "
    "payment and moderation clusters make them expensive to operate for individuals or small teams.",

    "This thesis builds a platform covering writing, review, reading, payment and governance with a "
    "single application and a single database. The front end uses Vue 3 and Element Plus, the back end "
    "uses Python and FastAPI, and data is stored in MySQL 8.0. It contains 23 tables, 83 API paths and "
    "24 pages. The application account is granted DML privileges only, and tables are created by a "
    "separate script.",

    "Readers get a home aggregation page, catalogue search, chapter reading, bookshelf and progress, "
    "book reviews, paragraph comments, paid purchase and a personal centre. Authors manage works, import "
    "chapters by pasting text with automatic segmentation, and submit works for review. Administrators "
    "handle book and chapter review, paragraph-comment moderation, reports, a sensitive-word list, users "
    "and recharge orders.",

    "Three design decisions are worth noting. Review is split into content review and shelf review, "
    "because compliance and scheduling are different concerns. Front-end visibility is consolidated into "
    "a single model attribute; it used to be duplicated in a dozen places and one change missed three of "
    "them. Chapters are reviewed before publication while paragraph comments are published before review, "
    "since waiting for approval on every comment would kill discussion.",

    "For protection, the server controls whether chapter text is sent: unpaid requests receive only a "
    "lock flag and empty content. Paid text carries a zero-width watermark for tracing, responses are "
    "marked no-store, and one account may read at most 40 chapters per minute. Sensitive words have two "
    "levels, blocking and manual review, and separators are stripped before matching, so forms such as "
    "“add-wechat” are still caught. APIs are rate limited by category and obviously scripted clients are "
    "rejected.",

    "Sixty-eight interface tests run against a separate database rebuilt from the schema script on every "
    "run, and all of them pass. Limitations are real: rate-limit state lives in process memory so the "
    "system is single-instance; search is a SQL LIKE match and will slow down as data grows; recharge is "
    "confirmed manually with no real payment gateway. These are discussed in Chapter 6.",

    "Key words: lightweight platform; FastAPI; Vue.js; MySQL; content review; paid reading; "
    "paragraph comment; rate limiting",
]

SUMMARY_61 = [
    "本文做的是一个能在很轻的部署条件下跑起来的连载小说平台。它不追求支撑大规模流量，"
    "而是把“作者写—管理员审—读者读—读者付费”这条链路打通，并且在内容治理和付费保护上给出可用的做法。",
    "功能层面，系统共 23 张表、83 个接口路径、24 个页面，覆盖读者、作者、管理员三类角色。"
    "读者端有首页、书库、阅读、书架与进度、书评、段落评论、投喂与关注、付费与个人中心；"
    "作者端有作品管理、章节粘贴导入与自动分章、提交审核与申请上架；"
    "管理端有书籍与章节审核、间贴审核、举报、敏感词、评论、用户、公告与订单管理。",
    "真正花时间的地方不是功能数量，而是状态一致。系统里有四处可见性判断：书籍是否上线、"
    "章节是否可读、间贴是否展示、审核队列该收哪些内容。最初这些判断散在各个服务里，"
    "调整一次语义就要全局搜索替换，漏一处就出错。后来把前三者收敛成模型上的属性，"
    "审核队列统一按状态过滤，问题才稳定下来。",
    "另外三个设计决定也值得记录。一是审核拆成两段，合规与排期分离；"
    "二是章节先审后发、间贴先发后审，按时效性区别对待；"
    "三是付费正文由服务端控制下发，配合零宽水印、禁止缓存与账号级限流，"
    "把“防白嫖”从“前端遮挡”变成“后端不发”。",
    "工程上还配套了 68 个接口自动化用例、两套部署方案（单机与容器）以及 10 份文档。"
    "测试与文档不是附加项：写用例时发现接口返回的金额字段含义与文档不一致，"
    "部署文档则是在“换台机器就起不来”之后才补齐的。",
]

SUMMARY_62 = [
    "系统有几处明显的不足，其中一部分是主动取舍，一部分是当时没做好。",
    "限流与封禁状态放在进程内存里，因此只能单实例运行，重启就清空。这是为了不加 Redis 做的取舍，"
    "代价很明确：一旦要多实例部署，限流就形同虚设。这个问题在文档和代码注释里都标注了。",
    "搜索用的是数据库模糊匹配，输入“剑”只能匹配到标题或作者里含剑的作品，"
    "正文里提到剑的搜不到；数据量再大，`LIKE '%词%'` 也无法走索引。"
    "要真正解决得引入分词与倒排索引，属于下一步工作。",
    "充值流程走的是“创建订单—人工确认到账”，没有对接真实支付网关，因此不具备结算、退款与对账能力。"
    "演示够用，作为真实业务是不合格的，这一点在部署文档里写明了。",
    "还有一个做完又删掉的功能：分卷。表和接口都写好了，前端也做了可折叠的卷树，"
    "但自测时发现卷树占掉左侧三分之一宽度、章节一多要滚很久，而演示数据里 22 本书有 21 本只有一个卷，"
    "留着反而比扁平列表难用，于是整体回滚。这算是一次失败尝试，但它说明“功能能做”和“功能有用”是两件事。",
    "后续改进的优先级大致是：先把限流迁到共享存储以支持多实例，再把搜索换成索引，"
    "然后接支付渠道，最后才考虑推荐。前两个影响的是系统能不能用，后两个影响的是好不好用。",
]


def find_heading(doc, text, level=None):
    for i, p in enumerate(doc.paragraphs):
        if not p.style.name.startswith("Heading"):
            continue
        if p.text.strip().startswith(text):
            if level is None or p.style.name == f"Heading {level}":
                return i
    return None


def replace_between(doc, start_idx, stop_predicate, new_texts, style="Normal"):
    """删除 start_idx 之后、满足 stop_predicate 之前的段落，插入新段落。"""
    body = doc.element.body
    children = list(body.iterchildren())

    paras = doc.paragraphs
    start_el = paras[start_idx]._element
    children_idx = children.index(start_el)

    stop_el = None
    for j in range(start_idx + 1, len(paras)):
        if stop_predicate(paras[j]):
            stop_el = paras[j]._element
            break

    end_idx = children.index(stop_el) if stop_el is not None else len(children)
    for el in children[children_idx + 1 : end_idx]:
        body.remove(el)

    anchor = start_el
    for text in new_texts:
        p = doc.add_paragraph(text, style=style)
        anchor.addnext(p._element)
        anchor = p._element


def main():
    doc = Document(str(DOC))

    # ---- 中文摘要：替换「摘要」标题到「关键词」之间 ----
    idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().replace(" ", "") == "摘要":
            idx = i
            break
    if idx is None:
        raise SystemExit("找不到摘要")

    # 关键词已包含在新段落最后一条，先删掉旧关键词段
    old_kw = None
    for j in range(idx + 1, len(doc.paragraphs)):
        if doc.paragraphs[j].text.strip().startswith("关键词"):
            old_kw = doc.paragraphs[j]
            break
    if old_kw is not None:
        old_kw._element.getparent().remove(old_kw._element)

    replace_between(
        doc,
        idx,
        lambda p: p.style.name == "Heading 1",
        ABSTRACT_CN,
    )
    print("  [OK] 中文摘要已重写")

    # ---- Abstract ----
    aidx = find_heading(doc, "Abstract", 1)
    if aidx is not None:
        replace_between(
            doc,
            aidx,
            lambda p: p.style.name == "Heading 1",
            ABSTRACT_EN,
        )
        print("  [OK] Abstract 已重写")

    # ---- 6.1 / 6.2 ----
    for title, texts in (("6.1 工作总结", SUMMARY_61), ("6.2 不足与展望", SUMMARY_62)):
        hidx = find_heading(doc, title)
        if hidx is None:
            print(f"  [MISS] 找不到 {title}")
            continue
        replace_between(doc, hidx, lambda p: p.style.name == "Heading 1", texts)
        print(f"  [OK] {title} 已重写")

    doc.save(str(DOC))
    print("已保存：", DOC.name)


if __name__ == "__main__":
    main()
