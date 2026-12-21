from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_run_font(run, cn_font, en_font="Times New Roman", size_pt=16, bold=False):
    """同时设置中文字体和英文字体/数字字体"""
    run.font.name = en_font
    run.font.size = Pt(size_pt)
    run.bold = bold
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en_font)
    rFonts.set(qn("w:hAnsi"), en_font)
    rFonts.set(qn("w:cs"), en_font)
    rFonts.set(qn("w:eastAsia"), cn_font)

def format_paragraph(p, line_spacing_pt=30, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent_pt=0, space_before=0, space_after=0):
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Pt(line_spacing_pt)
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    p.alignment = align
    if first_line_indent_pt:
        pf.first_line_indent = Pt(first_line_indent_pt)

def add_styled_text(p, text, cn_font, size_pt=16, bold=False):
    """按字符类型拆分中文与英文/数字，确保 Times New Roman 生效"""
    buf = ""
    is_ascii = None

    def flush(content):
        if not content:
            return
        r = p.add_run(content)
        set_run_font(r, cn_font=cn_font, en_font="Times New Roman", size_pt=size_pt, bold=bold)

    for ch in text:
        cur_ascii = ord(ch) < 128
        if is_ascii is None:
            is_ascii = cur_ascii
            buf = ch
        elif cur_ascii == is_ascii:
            buf += ch
        else:
            flush(buf)
            is_ascii = cur_ascii
            buf = ch
    flush(buf)

def build_docx(output_path="个人专业技术工作总结.docx"):
    doc = Document()

    # 页面设置（A4 常规页边距）
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.8)
        section.right_margin = Cm(2.6)

    # 字号对照：二号=22pt，三号=16pt
    SIZE_H0 = 22
    SIZE_BODY = 16

    # ==================== 封面 ====================
    for _ in range(5):
        p = doc.add_paragraph()
        format_paragraph(p, 30)

    p_cover_title = doc.add_paragraph()
    format_paragraph(p_cover_title, 36, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_styled_text(p_cover_title, "个人专业技术工作总结", cn_font="宋体", size_pt=SIZE_H0, bold=True)

    for _ in range(8):
        p = doc.add_paragraph()
        format_paragraph(p, 30)

    cover_fields = [
        "单位名称：乌鲁木齐水业投资发展集团有限公司",
        "总 结 人：                        ",
        "时    间：2026年12月              ",
    ]
    for line in cover_fields:
        p = doc.add_paragraph()
        format_paragraph(p, 32, align=WD_ALIGN_PARAGRAPH.LEFT)
        p.paragraph_format.left_indent = Cm(3.2)
        add_styled_text(p, line, cn_font="仿宋", size_pt=SIZE_BODY, bold=False)

    doc.add_page_break()

    # ==================== 正文 ====================
    p_title = doc.add_paragraph()
    format_paragraph(p_title, 34, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
    add_styled_text(p_title, "个人专业技术工作总结", cn_font="宋体", size_pt=SIZE_H0, bold=True)

    def add_body(text):
        p = doc.add_paragraph()
        format_paragraph(p, 30, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_indent_pt=32)
        add_styled_text(p, text, cn_font="仿宋", size_pt=SIZE_BODY, bold=False)
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        format_paragraph(p, 30, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent_pt=32)
        add_styled_text(p, text, cn_font="黑体", size_pt=SIZE_BODY, bold=False)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        format_paragraph(p, 30, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent_pt=32)
        add_styled_text(p, text, cn_font="楷体", size_pt=SIZE_BODY, bold=False)
        return p

    # 总述
    add_body(
        "本人立足供水营收业务与信息化运维岗位，围绕乌鲁木齐水业投资发展集团有限公司营收系统的安全稳定运行、"
        "业务功能升级改造、数据资产治理及跨部门/跨系统协同对接等核心任务，扎扎实实开展各项专业技术工作。"
        "现将主要工作情况总结如下："
    )

    # 一、主要工作内容介绍
    add_h1("一、主要工作内容介绍")

    add_h2("（一）营收系统日常运维保障")
    add_body(
        "1. 系统故障修复与应急处置：建立常态化系统巡检与问题响应机制，针对营收系统运行过程中出现的账务异常、"
        "接口报错、计费偏差、前台业务阻塞等问题，快速定位故障根因并完成修复，保障全市各供水区域抄表、计费、"
        "收费、发票开具及月末扎账等核心业务连续稳定运行。"
    )
    add_body(
        "2. 错误操作补救与业务兜底：针对一线收费及业务操作中因误操作导致的水表底数错误、用户档案误改、"
        "重复缴费/误销户、账期偏差等问题，在严格履行审批留痕与审计要求的前提下，通过后台数据核查与定向修复完成补救，"
        "最大限度降低业务影响与资金风险。"
    )
    add_body(
        "3. 数据核对与跨部门协同支撑：定期配合财务部、客服中心、营销部门及各区域营业所开展应收账款、实收水费、"
        "预存余额、阶梯/加收费用及票据开具情况的数据核对，及时排查并消除账实差异与口径偏差，为经营分析与财务结算提供准确依据。"
    )
    add_body(
        "4. 每日数据备份与安全加固：严格落实营收数据库每日备份、归档校验与容灾核查机制，确保关键业务数据可回溯、可恢复；"
        "同时持续关注系统权限与外围接口安全，及时修复潜在隐患，筑牢数据安全防线。"
    )

    add_h2("（二）营收系统升级与专项攻坚")
    add_body(
        "1. 米东供排水用户数据迁移：统筹完成米东供排水3万余户用户信息及水表最新底数从老系统向集团营收系统的全量迁移工作，"
        "完成字段映射、档案清洗、余额衔接与底数校验；上线后持续跟踪运行状态，确保迁移区域抄表收费业务平稳过渡、各项业务报表统计准确无误。"
    )
    add_body(
        "2. 一户多表户号归集：完成7万余户“一户多表”用户的户号归集专项工作，梳理并合并原本分散在多个户号下的同一户两块或多块水表，"
        "统一归属于同一用户主体下，理顺抄表计量、账单合并、缴费结算与客户服务管理口径。"
    )
    add_body(
        "3. 水表安装位置规范化治理：针对历史遗留的19万户水表安装位置信息不规范问题，制定地址标准与匹配规则，"
        "开展批量清洗、纠偏与同步更新，显著提升了现场抄表定位准确性与后续数据治理、GIS空间关联的基础数据质量。"
    )
    add_body(
        "4. 拆表与销户信息批量处理：面向7万余户需要拆表或销户的历史及存量用户信息，开展系统化批量核验与状态变更处理，"
        "确保在用表计台账与实际供水状态保持一致，减少“死户”“空表”对抄表率、产销差统计及报表核对的干扰。"
    )
    add_body(
        "5. 500个小区用户接收与全链路适配：全面推进500个小区（规划约41万户、46万块表，截至目前实际已录入21万户）的接收与系统适配工作，"
        "涵盖抄表APP上门走收与IC卡坐收流程升级、收费员账号配置与权限隔离、批量立户模板优化、基础水价与加收水价分离建模及专项统计等环节，"
        "支撑大规模用户稳妥并网。"
    )
    add_body(
        "6. 远传预付费水表模式升级：推进远传预付费水表业务在营收系统中的接入与管控升级（已接入1.6万余块远传预付费表），"
        "构建“先交钱、后用水”机制，实现新装宽限期（-10元）至常规管控（0元）的动态关阀阈值管理、日常虚拟扣费与月末账单闭环、"
        "低余额微信提醒及充值回调自动回写留痕，有效降低欠费敞口。"
    )
    add_body(
        "7. 报表自动化建设：针对月末核心应收实收报表人工取数耗时、核对繁琐（改造前通常需2至3个工作日）且易重复导数增加数据库负载的痛点，"
        "设计并落地报表自动化处理流水线，实现流式取数、模板装配、自动比对与“先汇总、后明细”门禁校验，将常规月末核对与生成时间压缩至30分钟以内，"
        "并复用至水务局接口与国资委填报等场景。"
    )

    add_h2("（三）营收数据治理体系建设")
    add_body(
        "1. 数据标准制定：结合供水营收业务特点与数据治理规范，梳理户号、表计、地址、水价、账单及缴费流水等核心主数据与指标口径，"
        "编制统一的数据标准与命名规则，从源头减少“一数多义、口径不一”问题。"
    )
    add_body(
        "2. 元数据采集与资产梳理：系统开展营收核心库表、字段含义、血缘关系及业务规则的元数据采集与建档工作，形成清晰的数据资产目录，"
        "为系统维护、问题溯源、接口对接及后续数字化分析奠定基础。"
    )
    add_body(
        "3. 分层设计数据集成任务：围绕贴源层、清洗明细层与汇总应用层进行数据集成任务的分层设计与调度优化，"
        "规范数据抽取、转换、校验与入库流程，兼顾数据加工效率与数据库运行稳定性。"
    )

    # 二、专业技术应用
    add_h1("二、专业技术应用")

    add_h2("（一）SQL与数据库调优应用")
    add_body(
        "面对营收核心库表数据量大、历史数据复杂、多表关联频繁的实际情况，充分运用SQL及存储过程开展大规模数据清洗、核对与迁移工作。"
        "在米东供排水3万余户迁移、7万余户一户多表归集、19万户地址规范化及7万余户拆表销户批量处理中，通过编写严谨的校验脚本、"
        "分批更新策略及事务回滚预案，在保证生产库性能平稳、锁冲突可控的前提下，高效完成数十万级数据的精准治理。"
    )

    add_h2("（二）Python生态（NumPy、Pandas）自动化开发")
    add_body(
        "针对日常数据核对、报表汇总、地址清洗及多源异构Excel台账处理等重复性高、容错率低的工作，积极引入Python语言及NumPy、"
        "Pandas等数据分析工具，将原本依赖人工公式拖拽与多表手工比对的流程重构为自动化脚本与流水线。通过分批流式读取控制内存开销，"
        "利用向量化运算与分组聚合快速完成应收实收比对、差异定位、模板自动填充与异常拦截，大幅缩短月末核对周期，显著降低人为差错率。"
    )

    add_h2("（三）Linux基础运维与任务调度应用")
    add_body(
        "结合日常运维与自动化任务部署需要，熟练运用Linux常用命令进行环境排查、日志检索、进程监控、文件传输与权限管理，"
        "配合定时任务实现数据同步、报表生成与备份状态的自动化巡检与留痕，提升日常技术运维的规范性与响应效率。"
    )

    # 三、其他工作
    add_h1("三、其他工作")
    add_body(
        "在做好营收系统核心运维与升级工作的同时，积极配合完成多项对外政务协同与集团内部系统对接任务："
    )
    add_body(
        "1. 不动产中心“水电气暖”过户联办对接：配合完成营收系统与不动产登记中心的数据及业务流程对接，打通过户联办信息传递与状态回写链路，"
        "助力用户“一窗受理、一次办结”，提升政务服务便民水平。"
    )
    add_body(
        "2. 公安局数据推送：按要求规范完成向公安部门定期推送用户基础信息及用水相关数据的工作，确保数据传输准确、及时、合规，做好信息安全管控。"
    )
    add_body(
        "3. 水务局大水量用户数据推送：完成向水务局定期推送月用水量10000方以上大用户水量信息的对接与报送任务，保障行业监管与水资源统计数据的时效性与准确性。"
    )
    add_body(
        "4. 集团内部系统数据与业务对接：统筹做好营收系统与集团内部GIS系统、远传集抄/预付费系统、智能客服系统等平台的数据交互与业务联动，"
        "消除信息孤岛，推动客户档案、表计空间位置、用抄费数据与线上服务能力协同共享。"
    )

    doc.save(output_path)
    print(f"已生成文档：{output_path}")

if __name__ == "__main__":
    build_docx()