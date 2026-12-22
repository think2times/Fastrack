import glob
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 注册本机字体（优先用 Windows 挂载的字体）
font_paths = [
    "/mnt/c/Windows/Fonts/simhei.ttf",
    "/mnt/c/Windows/Fonts/simfang.ttf",
    "/mnt/c/Windows/Fonts/simkai.ttf",
    "/mnt/c/Windows/Fonts/times.ttf",
    "/mnt/c/Windows/Fonts/timesbd.ttf",
]
for pat in [
    "/mnt/c/Windows/Fonts/*[mM][sS][yY][hH]*.[tT][tT][cC]",
    "/mnt/c/Windows/Fonts/*[nN][oO][tT][oO][sS][aA][nN][sS][sS][cC]*.[tT][tT][fF]",
    "/mnt/c/Windows/Fonts/*[sS][iI][mM][hH][eE][iI]*.[tT][tT][fF]",
    "/mnt/c/Windows/Fonts/*[sS][iI][mM][fF][aA][nN][gG]*.[tT][tT][fF]",
    "/mnt/c/Windows/Fonts/*[tT][iI][mM][eE][sS]*.[tT][tT][fF]",
]:
    font_paths.extend(glob.glob(pat))

for p in dict.fromkeys(font_paths):
    try:
        font_manager.fontManager.addfont(p)
    except Exception:
        pass

installed = {f.name for f in font_manager.fontManager.ttflist}
FONT_TITLE = (
    "Microsoft YaHei"
    if "Microsoft YaHei" in installed
    else ("SimHei" if "SimHei" in installed else "DejaVu Sans")
)
FONT_BODY = (
    "FangSong"
    if "FangSong" in installed
    else ("Noto Sans SC" if "Noto Sans SC" in installed else "DejaVu Sans")
)

plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = [FONT_BODY, FONT_TITLE, "DejaVu Sans"]


def out_path(filename: str) -> str:
    return os.path.join(BASE_DIR, filename)


# ==================== 图一 & 图二 ====================

def draw_card(ax, x, y, w, h, title, metric, bullets, header_color, bg_tint, border_color):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.006,rounding_size=0.015",
        linewidth=1.5, edgecolor=border_color, facecolor="white"
    )
    ax.add_patch(box)

    hh = 0.065
    hdr = patches.FancyBboxPatch(
        (x, y + h - hh), w, hh, boxstyle="round,pad=0.006,rounding_size=0.012",
        linewidth=0, facecolor=header_color
    )
    ax.add_patch(hdr)
    ax.text(
        x + w / 2, y + h - hh / 2, title, ha="center", va="center",
        color="white", fontsize=11.5, fontweight="bold", fontfamily=FONT_TITLE
    )

    mh = 0.055
    mbar = patches.Rectangle((x, y + h - hh - mh), w, mh, facecolor=bg_tint, edgecolor="none")
    ax.add_patch(mbar)
    ax.text(
        x + w / 2, y + h - hh - mh / 2, metric, ha="center", va="center",
        color=header_color, fontsize=10, fontweight="bold", fontfamily=FONT_TITLE
    )

    start_y = y + h - hh - mh - 0.045
    step = (start_y - y - 0.02) / max(len(bullets), 1)
    body_font = "Microsoft YaHei" if FONT_BODY == "FangSong" else FONT_BODY
    for i, b in enumerate(bullets):
        by = start_y - i * step
        ax.text(
            x + 0.014, by, "•", ha="left", va="top",
            color=header_color, fontsize=9.5, fontfamily="DejaVu Sans", clip_on=True
        )
        ax.text(
            x + 0.030, by, b, ha="left", va="top",
            color="#1F2937", fontsize=9.2, fontfamily=body_font, clip_on=True
        )


def make_fig1():
    fig, ax = plt.subplots(figsize=(14, 6.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    cols = [
        (
            0.02, "业务接入层：500个小区全链路适配", "已录入 21万户 / 规划 41万户（46万块表）",
            [
                "升级抄表APP：上门走收 + IC卡坐收",
                "58名收费员账号配置与权限隔离",
                "批量立户模板优化与地址库前置补齐",
                "新增45种水价：基础与加收分离建模",
                "加收专项统计与四类性质水量折算",
            ],
            "#1D4ED8", "#EFF6FF", "#2563EB",
        ),
        (
            0.353, "收费管控层：远传预付费模式升级", "已接入 1.6 万余块远传预付费表",
            [
                "“先交钱、后用水”机制降低欠费敞口",
                "动态关阀阈值：新装 -10元 → 常规 0元",
                "日常虚拟扣费与月末账单闭环",
                "余额低于默认阈值推送微信提醒",
                "充值回调自动回写关阀阈值",
            ],
            "#0F766E", "#F0FDFA", "#0D9488",
        ),
        (
            0.686, "数据核算与报送层：报表自动化系统", "常规月末核对与生成 < 30 分钟",
            [
                "Python流式取数：DataStreamer",
                "核心组件：ReportEngine + TaskFactory",
                "“先汇总、后明细”门禁拦截无效重导",
                "月末核心应收实收报表自动核对导出",
                "复用至水务局接口与国资委填报",
            ],
            "#15803D", "#F0FDF4", "#16A34A",
        ),
    ]
    for x, t, m, b, hc, bt, bc in cols:
        draw_card(ax, x, 0.27, 0.294, 0.68, t, m, b, hc, bt, bc)

    ax.annotate(
        "", xy=(0.5, 0.175), xytext=(0.5, 0.265),
        arrowprops=dict(arrowstyle="-|>", lw=1.6, ls="--", color="#64748B")
    )
    ax.text(
        0.512, 0.22, "统一支撑营收闭环", va="center", ha="left",
        fontsize=9.5, color="#475569", fontfamily=FONT_BODY
    )

    bot_box = patches.Rectangle((0.02, 0.03), 0.96, 0.135, facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.2)
    ax.add_patch(bot_box)
    ax.plot([0.02, 0.98], [0.115, 0.115], color="#94A3B8", lw=1.0)
    ax.text(
        0.5, 0.14, "综合成效与应用价值", ha="center", va="center",
        fontsize=10.5, fontweight="bold", color="#0F172A", fontfamily=FONT_TITLE
    )

    items = [
        ("质量提升：", "基础与加收分离，重扎闭环合规"),
        ("安全增强：", "阈值专表自控，58账号权限审计"),
        ("效率跃升：", "月末核对压缩至30分钟内"),
        ("资源减负：", "门禁阻断重导，降低数据库I/O"),
    ]
    w_cell = 0.96 / 4
    for i, (k, v) in enumerate(items):
        cx = 0.02 + i * w_cell
        if i > 0:
            ax.plot([cx, cx], [0.03, 0.115], color="#94A3B8", lw=1.0)
        ax.text(
            cx + 0.012, 0.072, f"{k}{v}", va="center", ha="left",
            fontsize=9.2, color="#1F2937", fontfamily=FONT_BODY
        )

    plt.tight_layout(pad=0.2)
    plt.savefig(out_path("fig1_overview.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()


def draw_lane(ax, y, h, title, color, bg, steps, is_conflict=False):
    lane = patches.FancyBboxPatch(
        (0.02, y), 0.96, h, boxstyle="round,pad=0.004,rounding_size=0.012",
        linewidth=1.5, edgecolor=color, facecolor=bg
    )
    ax.add_patch(lane)
    ax.text(
        0.035, y + h - 0.032, title, ha="left", va="center",
        fontsize=11, fontweight="bold", color=color, fontfamily=FONT_TITLE
    )

    if not is_conflict:
        n = len(steps)
        gap = 0.045
        bw = (0.91 - gap * (n - 1)) / n
        by = y + 0.03
        bh = h - 0.095
        for i, (top_t, sub_t) in enumerate(steps):
            bx = 0.045 + i * (bw + gap)
            node = patches.FancyBboxPatch(
                (bx, by), bw, bh, boxstyle="round,pad=0.004,rounding_size=0.01",
                linewidth=1.2, edgecolor="#475569", facecolor="white"
            )
            ax.add_patch(node)
            ax.text(
                bx + bw / 2, by + bh * 0.64, top_t, ha="center", va="center",
                fontsize=10, fontweight="bold", color="#0F172A", fontfamily=FONT_TITLE
            )
            ax.text(
                bx + bw / 2, by + bh * 0.30, sub_t, ha="center", va="center",
                fontsize=9.2, color="#334155", fontfamily=FONT_BODY
            )
            if i < n - 1:
                ax.annotate(
                    "", xy=(bx + bw + gap - 0.005, by + bh / 2),
                    xytext=(bx + bw + 0.005, by + bh / 2),
                    arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#475569")
                )
    else:
        by = y + 0.03
        bh = h - 0.095
        boxes = [
            (0.045, 0.17, "收费自动入账", "上月26日–本月25日实时归集", "#475569", "white"),
            (0.245, 0.17, "月底扎账后", "才可获取加收总额", "#475569", "white"),
            (0.545, 0.19, "置业公司诉求", "需扎账后折量加抄", "#DC2626", "#FFF5F5"),
            (0.765, 0.19, "财务部红线", "折算水量严禁跨期", "#DC2626", "#FFF5F5"),
        ]
        for bx, bw, tt, st, ec, fc in boxes:
            node = patches.FancyBboxPatch(
                (bx, by), bw, bh, boxstyle="round,pad=0.004,rounding_size=0.01",
                linewidth=1.3, edgecolor=ec, facecolor=fc
            )
            ax.add_patch(node)
            ax.text(
                bx + bw / 2, by + bh * 0.64, tt, ha="center", va="center",
                fontsize=9.8, fontweight="bold", color=ec if ec == "#DC2626" else "#0F172A",
                fontfamily=FONT_TITLE
            )
            ax.text(
                bx + bw / 2, by + bh * 0.30, st, ha="center", va="center",
                fontsize=9.0, color="#334155", fontfamily=FONT_BODY
            )
        ax.annotate(
            "", xy=(0.242, by + bh / 2), xytext=(0.218, by + bh / 2),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#475569")
        )
        ax.annotate(
            "", xy=(0.542, by + bh / 2), xytext=(0.418, by + bh / 2),
            arrowprops=dict(arrowstyle="<->", lw=1.8, ls="--", color="#DC2626")
        )
        ax.text(
            0.48, by + bh / 2 + 0.035, "冲突", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#DC2626", fontfamily=FONT_TITLE
        )
        ax.annotate(
            "", xy=(0.762, by + bh / 2), xytext=(0.738, by + bh / 2),
            arrowprops=dict(arrowstyle="<->", lw=1.8, color="#DC2626")
        )


def make_fig2():
    fig, ax = plt.subplots(figsize=(14, 6.4), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_lane(
        ax, 0.69, 0.27, "传统模式：15日截断录入（以时效换折量窗口）", "#64748B", "#F8FAFC",
        [
            ("1日–15日", "正常抄表收费与录入"),
            ("15日截断", "正常收费，但暂停录入，\n15日后的缴费顺延至下月录入"),
            ("16日至月底", "计算折量并组织加抄收费"),
            ("月底结账", "水量计入当月"),
        ]
    )
    draw_lane(
        ax, 0.365, 0.27, "直接升级系统：全月自动入账引发“时间死锁”", "#B91C1C", "#FEF2F2",
        [], is_conflict=True
    )
    draw_lane(
        ax, 0.04, 0.27, "改进后方案：“先折量加抄、后调账重扎”闭环", "#15803D", "#F0FDF4",
        [
            ("1. 初步结账", "正常抄表、收费与结账"),
            ("2. 分区折算", "根据初步结账结果生成加收水费报表"),
            ("3. 账期回写", "六中心按四类用水性质分别上量收费，\n系统调整加收水量账期"),
            ("4. 重新扎账", "触发二次扎账，折量加抄水费计入当月，\n加收金额结余顺延至下月"),
        ]
    )

    plt.tight_layout(pad=0.2)
    plt.savefig(out_path("fig2_deadlock.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()


# ==================== 图三 ~ 图五 ====================

def draw_box(ax, x, y, w, h, title, body, edge="#334155", face="#FFFFFF", title_color="#0F172A", lw=1.4):
    rect = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012",
        linewidth=lw, edgecolor=edge, facecolor=face
    )
    ax.add_patch(rect)
    if body:
        ax.text(
            x + w / 2, y + h * 0.65, title, ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=title_color, fontfamily=FONT_TITLE
        )
        ax.text(
            x + w / 2, y + h * 0.30, body, ha="center", va="center",
            fontsize=9.2, color="#334155", fontfamily=FONT_BODY
        )
    else:
        ax.text(
            x + w / 2, y + h / 2, title, ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=title_color, fontfamily=FONT_TITLE
        )


def make_fig3_state_machine():
    fig, ax = plt.subplots(figsize=(14, 5.6), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    states = [
        (0.03, 0.56, 0.19, 0.28, "新表/换表", "初始阈值 -10 元\n宽限期防误关阀", "#1D4ED8", "#EFF6FF"),
        (0.28, 0.56, 0.19, 0.28, "常规管控", "阈值切换至 0 元\n先交钱、后用水", "#0F766E", "#F0FDFA"),
        (0.53, 0.56, 0.19, 0.28, "低余预警", "余额低于默认阈值\n触发微信充值提醒", "#B45309", "#FFFBEB"),
        (0.78, 0.56, 0.19, 0.28, "关阀/待充", "达到关阀线限制\n等待充值回调解锁", "#B91C1C", "#FEF2F2"),
    ]
    for x, y, w, h, t, b, ec, fc in states:
        draw_box(ax, x, y, w, h, t, b, edge=ec, face=fc, title_color=ec, lw=1.6)

    for x1, x2, lbl in [
        (0.224, 0.276, "首充/转常规"),
        (0.474, 0.526, "日扣费穿透"),
        (0.724, 0.776, "余额耗尽"),
    ]:
        ax.annotate(
            "", xy=(x2, 0.70), xytext=(x1, 0.70),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#475569")
        )
        ax.text(
            (x1 + x2) / 2, 0.75, lbl, ha="center", va="center",
            fontsize=8.6, color="#334155", fontfamily=FONT_BODY
        )

    draw_box(
        ax, 0.14, 0.12, 0.31, 0.24, "充值回调与阈值回写",
        "关阀阈值表自动更新阈值\n同步恢复供水状态", "#15803D", "#F0FDF4", title_color="#15803D"
    )
    draw_box(
        ax, 0.55, 0.12, 0.31, 0.24, "账单与审计留痕",
        "虚拟扣费对齐月末账单\n全程记录变更轨迹", "#334155", "#F8FAFC", title_color="#0F172A"
    )

    ax.annotate(
        "", xy=(0.295, 0.555), xytext=(0.295, 0.365),
        arrowprops=dict(arrowstyle="-|>", lw=1.6, ls="--", color="#15803D")
    )
    ax.text(
        0.308, 0.46, "回调生效回常规", ha="left", va="center",
        fontsize=8.8, color="#15803D", fontfamily=FONT_BODY
    )

    ax.annotate(
        "", xy=(0.875, 0.555), xytext=(0.74, 0.365),
        arrowprops=dict(arrowstyle="-|>", lw=1.6, ls="--", color="#15803D")
    )
    ax.text(
        0.835, 0.46, "缴费解锁", ha="left", va="center",
        fontsize=8.8, color="#15803D", fontfamily=FONT_BODY
    )

    ax.annotate(
        "", xy=(0.546, 0.24), xytext=(0.454, 0.24),
        arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#475569")
    )

    plt.tight_layout(pad=0.2)
    plt.savefig(out_path("fig3_state_machine.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()


def make_fig4_report_pipeline():
    fig, ax = plt.subplots(figsize=(14, 5.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    stages = [
        (0.02, 0.38, 0.16, 0.42, "数据源层", "Oracle 营收库\n账务 / 预付费 / 加收", "#475569", "#F8FAFC"),
        (0.22, 0.38, 0.16, 0.42, "DataStreamer", "分批流式取数\n控制内存与连接开销", "#1D4ED8", "#EFF6FF"),
        (0.42, 0.38, 0.17, 0.42, "门禁校验层", "“先汇总、后明细”\n拦截无效重导与缺口", "#B91C1C", "#FEF2F2"),
        (0.63, 0.38, 0.16, 0.42, "TaskFactory &\nReportEngine", "模板装配与核对\n应收实收自动比对", "#0F766E", "#F0FDFA"),
        (0.83, 0.38, 0.15, 0.42, "多端输出", "核心报表归档\n水务局 / 国资委报送", "#15803D", "#F0FDF4"),
    ]
    for x, y, w, h, t, b, ec, fc in stages:
        draw_box(ax, x, y, w, h, t, b, edge=ec, face=fc, title_color=ec, lw=1.5)

    for x1, x2 in [(0.184, 0.216), (0.384, 0.416), (0.594, 0.626), (0.794, 0.826)]:
        ax.annotate(
            "", xy=(x2, 0.59), xytext=(x1, 0.59),
            arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#475569")
        )

    draw_box(
        ax, 0.38, 0.08, 0.25, 0.18, "阻断告警与复核",
        "拒绝重跑整批明细，降低数据库 I/O", "#DC2626", "#FFF5F5", title_color="#DC2626"
    )
    ax.annotate(
        "", xy=(0.505, 0.268), xytext=(0.505, 0.375),
        arrowprops=dict(arrowstyle="-|>", lw=1.5, ls="--", color="#DC2626")
    )
    ax.text(
        0.52, 0.32, "校验失败", ha="left", va="center",
        fontsize=8.8, color="#DC2626", fontfamily=FONT_BODY
    )

    plt.tight_layout(pad=0.2)
    plt.savefig(out_path("fig4_report_pipeline.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()


def make_fig5_metrics_comparison():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 4.8), dpi=300)

    # 左图：月末核心报表核对耗时（小时）
    labels_t = ["传统人工核对", "改造后自动化"]
    vals_t = [16.0, 0.5]  # 2–3 个工作日按 8h/d 取保守下限 16h；<30 分钟折合 0.5h
    bars1 = ax1.bar(
        labels_t, vals_t, width=0.5,
        color=["#94A3B8", "#94A3B8"], edgecolor="#334155", linewidth=1.0
    )
    ax1.set_title("月末核心报表核对耗时（小时）", fontsize=11, fontweight="bold", fontfamily=FONT_TITLE, pad=12)
    ax1.set_ylabel("小时", fontsize=10, fontfamily=FONT_BODY)
    ax1.set_ylim(0, 22)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_axisbelow(True)

    disp_t = ["16–24h（2–3工作日）", "< 0.5h"]
    for bar, v, d in zip(bars1, vals_t, disp_t):
        ax1.text(
            bar.get_x() + bar.get_width() / 2, v + 0.6, d,
            ha="center", va="bottom", fontsize=9.2, fontweight="bold", fontfamily=FONT_BODY
        )

    labels_s = ["接入户数\n(万户)", "接入表计\n(万块)", "远传预付费\n(万块)"]
    done_s = [21.0, 21.0, 1.6]
    rem_s = [20.0, 25.0, 40.4]

    colors_main = ["#1D4ED8", "#1D4ED8", "#1E40AF"]
    colors_rem_bg = ["#DBEAFE", "#DBEAFE", "#EFF6FF"]
    colors_rem_edge = ["#1D4ED8", "#1D4ED8", "#1E40AF"]

    x_pos = list(range(len(labels_s)))
    for i in x_pos:
        ax2.bar(
            i, done_s[i], width=0.52,
            color=colors_main[i], edgecolor="#334155", linewidth=1.0,
            label="已完成/已接入" if i == 0 else "_nolegend_"
        )
        if rem_s[i] > 0:
            ax2.bar(
                i, rem_s[i], bottom=done_s[i], width=0.52,
                facecolor=colors_rem_bg[i], edgecolor=colors_rem_edge[i],
                hatch="//", linewidth=1.0,
                label="待录入/待推广" if i == 0 else "_nolegend_"
            )

    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels_s)
    ax2.set_ylabel("万", fontsize=10, fontfamily=FONT_BODY)

    disp = ["21万/41万", "21万/46万", "1.6万/42万"]
    tops = [d + r for d, r in zip(done_s, rem_s)]
    ax2.set_ylim(0, max(tops) * 1.18)
    for i, (top_v, d) in enumerate(zip(tops, disp)):
        ax2.text(
            i, top_v + max(tops) * 0.025, d, ha="center", va="bottom",
            fontsize=9.5, fontweight="bold", fontfamily=FONT_BODY
        )

    ax2.legend(loc="upper right", frameon=True, fontsize=8.8)

    plt.tight_layout(pad=1.2)
    plt.savefig(out_path("fig5_metrics_comparison.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3_state_machine()
    make_fig4_report_pipeline()
    make_fig5_metrics_comparison()
    print(f"Done. Saved fig1..fig5 to {BASE_DIR}")