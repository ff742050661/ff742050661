#!/usr/bin/env python
"""
欧洲沙发床成床形态尺寸调研报告 - PDF 生成器
"""

from fpdf import FPDF
import os

FONT_DIR = r"C:\Windows\Fonts"
FONT_REGULAR = os.path.join(FONT_DIR, "方正兰亭黑.TTF")
FONT_BOLD = os.path.join(FONT_DIR, "方正兰亭粗黑.TTF")

class ReportPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=25)
        # Register Chinese fonts
        self.add_font("FZLT", "", FONT_REGULAR)
        self.add_font("FZLT", "B", FONT_BOLD)

    def header(self):
        if self.page_no() > 1:
            self.set_font("FZLT", "", 8)
            self.set_text_color(130, 130, 130)
            self.cell(0, 10, "欧洲沙发床成床尺寸调研报告 | 2026.05", align="L")
            self.cell(0, 10, f"第 {self.page_no()} 页", align="R", new_x="LMARGIN", new_y="NEXT")
            self.line(10, 18, 200, 18)
            self.ln(5)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-15)
        self.set_font("FZLT", "", 7)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, "专业机密 - 仅供内部研发使用", align="C")

    def title1(self, text):
        self.set_font("FZLT", "B", 18)
        self.set_text_color(25, 60, 120)
        self.cell(0, 12, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(25, 60, 120)
        self.line(10, self.get_y() + 1, 200, self.get_y() + 1)
        self.ln(6)

    def title2(self, text):
        self.set_font("FZLT", "B", 14)
        self.set_text_color(40, 80, 150)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def title3(self, text):
        self.set_font("FZLT", "B", 11)
        self.set_text_color(60, 60, 60)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body_text(self, text):
        self.set_font("FZLT", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet(self, text, indent=15):
        x = self.get_x()
        self.set_x(x + indent)
        self.set_font("FZLT", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(190 - indent, 5.5, f"- {text}")
        self.ln(0.5)

    def simple_table(self, headers, rows, col_widths=None):
        """Draw a table with headers and rows"""
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)

        # Header
        self.set_font("FZLT", "B", 9)
        self.set_fill_color(25, 60, 120)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 8, h, border=1, fill=True, align="C")
        self.ln()

        # Rows
        self.set_font("FZLT", "", 9)
        self.set_text_color(50, 50, 50)
        fill = False
        for row in rows:
            if fill:
                self.set_fill_color(235, 240, 250)
            else:
                self.set_fill_color(255, 255, 255)

            max_lines = 1
            for i, cell_text in enumerate(row):
                lines = self.multi_cell(col_widths[i], 6, str(cell_text), dry_run=True, output="LINES")
                max_lines = max(max_lines, len(lines))

            row_height = max(6 * max_lines, 7)
            y_before = self.get_y()
            x_start = self.get_x()

            if y_before + row_height > self.h - 25:
                self.add_page()
                # Reprint header
                self.set_font("FZLT", "B", 9)
                self.set_fill_color(25, 60, 120)
                self.set_text_color(255, 255, 255)
                for i, h in enumerate(headers):
                    self.cell(col_widths[i], 8, h, border=1, fill=True, align="C")
                self.ln()
                self.set_font("FZLT", "", 9)
                self.set_text_color(50, 50, 50)
                y_before = self.get_y()
                x_start = self.get_x()
                if fill:
                    self.set_fill_color(235, 240, 250)
                else:
                    self.set_fill_color(255, 255, 255)

            for i, cell_text in enumerate(row):
                x = x_start + sum(col_widths[:i])
                self.set_xy(x, y_before)
                self.rect(x, y_before, col_widths[i], row_height, style="DF" if fill else "D")
                self.set_xy(x + 1, y_before + 1)
                self.multi_cell(col_widths[i] - 2, 6, str(cell_text))

            self.set_xy(x_start, y_before + row_height)
            fill = not fill
        self.ln(4)

    def highlight_box(self, text):
        """Draw a highlighted box with key insight"""
        self.set_fill_color(240, 245, 255)
        self.set_draw_color(25, 60, 120)
        y = self.get_y()
        if y + 20 > self.h - 25:
            self.add_page()
            y = self.get_y()
        self.rect(12, y, 186, 20, style="DF")
        self.set_xy(15, y + 2)
        self.set_font("FZLT", "B", 9)
        self.set_text_color(25, 60, 120)
        self.cell(0, 5, "Key Insight", new_x="LMARGIN", new_y="NEXT")
        self.set_x(15)
        self.set_font("FZLT", "", 9)
        self.set_text_color(60, 60, 60)
        self.multi_cell(180, 5, text)
        self.ln(4)


def build_report():
    pdf = ReportPDF()

    # ===========================
    # COVER PAGE
    # ===========================
    pdf.add_page()
    pdf.ln(60)
    pdf.set_font("FZLT", "B", 28)
    pdf.set_text_color(25, 60, 120)
    pdf.cell(0, 15, "欧洲沙发床成床形态", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, "尺寸调研报告", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font("FZLT", "", 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, "European Sofa Bed Bed-Mode Size Market Research", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_draw_color(25, 60, 120)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(20)
    pdf.set_font("FZLT", "", 11)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "报告日期：2026年5月", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "用途：新品开发 - 欧洲市场沙发床产品规划", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "类别：市场调研 / 产品规划", align="C", new_x="LMARGIN", new_y="NEXT")

    # ===========================
    # TABLE OF CONTENTS
    # ===========================
    pdf.add_page()
    pdf.title1("目录")
    toc_items = [
        ("一、市场主流尺寸一览", ""),
        ("二、主流尺寸深度分析", ""),
        ("   2.1  140 x 200 cm - 最普遍的欧洲沙发床尺寸", ""),
        ("   2.2  160 x 200 cm - 提升舒适度的最优解", ""),
        ("   2.3  180 x 200 cm - 高端细分市场", ""),
        ("三、床垫厚度的行业标准", ""),
        ("四、尺寸成因的底层逻辑", ""),
        ("五、新品开发尺寸建议", ""),
        ("六、竞品参数速查", ""),
    ]
    for item, _page in toc_items:
        if item.startswith("   "):
            pdf.set_font("FZLT", "", 11)
        else:
            pdf.set_font("FZLT", "B", 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(0, 8, item, new_x="LMARGIN", new_y="NEXT")

    # ===========================
    # SECTION 1: MARKET OVERVIEW
    # ===========================
    pdf.add_page()
    pdf.title1("一、市场主流尺寸一览")
    pdf.body_text(
        "欧洲大陆沙发床成床（展开后床垫尺寸）以长度 200cm 为标准，"
        "宽度因用途而异。下表列出核心尺寸分级与市场定位："
    )

    pdf.simple_table(
        ["尺寸 (cm)", "欧洲名称", "定位", "市场占有率"],
        [
            ["90 x 200", "Single (单人)", "儿童/客房/极小型客厅", "* *"],
            ["120 x 200", "Small Double", "紧凑双人/小空间", "* * *"],
            ["140 x 200", 'Double / "2.5 places"', "最主流双人尺寸", "* * * * *"],
            ["160 x 200", 'Queen / "3 places"', "情侣首选双人尺寸", "* * * * *"],
            ["180 x 200", "King / Grand King", "豪华双人/大空间", "* *"],
        ],
        [28, 42, 65, 55]
    )

    pdf.body_text(
        "注：英国标准为 135x190 (Double)、150x200 (King)，"
        "与欧陆不同。在欧洲大陆市场开发，应以欧陆尺寸为准。"
    )

    # ===========================
    # SECTION 2: DEEP ANALYSIS
    # ===========================
    pdf.add_page()
    pdf.title1("二、主流尺寸深度分析")

    pdf.title2("2.1  140 x 200 cm - 欧洲最普遍的沙发床尺寸")
    pdf.body_text(
        "市场地位：最畅销尺寸。IKEA Friheten(144x199)、Gronlid(140x200)等爆款均采用此规格。"
    )
    pdf.title3("形成原因")
    pdf.bullet("欧洲（尤其法国、意大利、西班牙）城市小户型比例高，客厅面积有限")
    pdf.bullet("140cm 宽可睡两人（各70cm），是双人沙发床的最小可行性宽度")
    pdf.bullet("沙发形态下总宽约 200-220cm，适配多数欧洲客厅")
    pdf.bullet("欧洲标准双人床垫尺寸就是 140x190/200cm，供应链成熟")
    pdf.bullet("床品（床单、被套）配套齐全，消费者无后顾之忧")

    pdf.title3("优势")
    pdf.bullet("沙发形态紧凑，适合10-15m2客厅")
    pdf.bullet("价格最亲民，供应链成本最低")
    pdf.bullet("展开后相当于标准双人床，住宿体验可接受")
    pdf.bullet("搬运方便，适配欧洲窄楼道/电梯")

    pdf.title3("劣势")
    pdf.bullet("双人睡眠宽度仅每人70cm（标准双人床应为每人90cm+）")
    pdf.bullet("两人同睡时翻身相互干扰明显")
    pdf.bullet("不适合长期作为主床使用")

    # 2.2
    pdf.add_page()
    pdf.title2("2.2  160 x 200 cm - 提升舒适度的最优解")
    pdf.body_text(
        "市场地位：德法最畅销尺寸，被称为情侣首选。增速最快的尺寸段。"
    )
    pdf.title3("形成原因")
    pdf.bullet("欧洲新一代消费者对沙发床的期望值提高 -- 从客人来了凑合一晚到日常也能舒适睡")
    pdf.bullet("欧洲人平均身高增长（荷兰男性均高183cm，德国男性均高180cm），对200cm长度需求刚性")
    pdf.bullet("160cm 宽 = 每人80cm，睡眠独立性和140有本质区别")
    pdf.bullet("IKEA 等巨头推动：SODERHAMN(156x195)、Holmsund(140x204)等带动市场教育")

    pdf.title3("优势")
    pdf.bullet("每人80cm宽，睡眠质量接近标准双人床（90cm/人）")
    pdf.bullet("舒适度 vs 占地的最佳平衡点 -- 沙发形态宽约 220-240cm")
    pdf.bullet("适合中高频使用（每周3-5晚），可替代主床使用")
    pdf.bullet("市场增长最快，消费者认知度持续提升")

    pdf.title3("劣势")
    pdf.bullet("沙发形态比140版本宽约20cm，小户型需确认摆放空间")
    pdf.bullet("展开需要更大前方空间（约160cm+纵深）")
    pdf.bullet("价格比140版高15-30%")
    pdf.bullet("床品需专用尺寸（非标准140或180通用款）")

    # 2.3
    pdf.add_page()
    pdf.title2("2.3  180 x 200 cm - 高端细分市场")
    pdf.body_text(
        "市场地位：仅占市场份额约 10-15%，集中在高端品牌和大型模块沙发。"
    )
    pdf.title3("优势")
    pdf.bullet("每人90cm宽，睡眠体验等同于标准大床")
    pdf.bullet("适合每日使用")
    pdf.bullet("高端市场的差异化卖点")

    pdf.title3("劣势")
    pdf.bullet("沙发形态总宽超250cm，多数欧洲客厅放不下")
    pdf.bullet("价格昂贵（比160版贵40-60%）")
    pdf.bullet("搬运困难（欧洲老式建筑楼梯窄）")
    pdf.bullet("床品选择少，且偏贵")
    pdf.bullet("多数品牌不提供此尺寸，可选范围窄")

    # ===========================
    # SECTION 3: MATTRESS THICKNESS
    # ===========================
    pdf.add_page()
    pdf.title1("三、床垫厚度的行业标准")
    pdf.body_text(
        "床垫厚度是决定舒适度的关键参数，也是设计中最核心的权衡点。"
    )

    pdf.simple_table(
        ["厚度", "常见场景", "舒适度", "折叠难度"],
        [
            ["8-10 cm", "低端/临时用", "* *", "容易"],
            ["10-12 cm", "IKEA主流（LYCKSELE 10cm）", "* * *", "较容易"],
            ["12-14 cm", "行业舒适门槛（GRONLID 12cm）", "* * * *", "中等"],
            ["14-18 cm", "高端品牌（Furl 18cm）", "* * * * *", "较难"],
            ["18-25 cm", "标准床垫厚度", "* * * * *", "很难折叠"],
        ],
        [25, 60, 35, 30]
    )

    pdf.highlight_box(
        "12cm 是公认的舒适度门槛。低于12cm，使用者会明显感觉到下方金属框架的横梁。"
    )

    pdf.title3("厚度设计的两难（Trade-off）")
    pdf.body_text(
        "每一厘米的厚度增加，都会让折叠后的沙发靠背更臃肿，需要更复杂的折叠机制。"
        "这是沙发床设计中最根本的矛盾。"
        " -- 摘自欧洲专利 EP0323809NWB1"
    )

    # ===========================
    # SECTION 4: UNDERLYING LOGIC
    # ===========================
    pdf.add_page()
    pdf.title1("四、尺寸成因的底层逻辑")

    pdf.title2("1. 欧洲住宅结构")
    pdf.bullet("欧洲（尤其法国、德国、意大利）城市公寓客厅面积多在 15-25m2")
    pdf.bullet("沙发区域通常只占客厅的 30-40%，即 5-8m2")
    pdf.bullet("这对沙发形态的宽度和展开纵深形成硬约束")

    pdf.title2("2. 欧洲人体尺寸")
    pdf.bullet("欧洲男性平均身高 178-183cm（vs 亚洲 170-175cm）")
    pdf.bullet("200cm 长度已成刚需 -- 这也是为什么南欧老款 190cm 长度正在被淘汰")

    pdf.title2("3. 供应链成熟度")
    pdf.bullet("欧洲标准床垫尺寸就是 140/160/180 x 200cm")
    pdf.bullet("沙发床使用标准尺寸意味着可配标准床品、床垫供应商直接供货、物流包装标准化")

    pdf.title2("4. 折叠机构技术约束")
    pdf.bullet("当前主流折叠机构（点击式/拉出式/书折叠式）对折叠后的总厚度有限制")
    pdf.bullet("沙发靠背（含折叠后的床垫）厚度一般不超过 30cm，否则视觉比例失调")

    pdf.title2("5. 法规标准")
    pdf.bullet("EN 1334:1996 规定了床和床垫的测量方法与公差")
    pdf.bullet("欧盟对家具的防火、甲醛等环保要求也间接影响填充材料选择和厚度设计")

    # ===========================
    # SECTION 5: RECOMMENDATIONS
    # ===========================
    pdf.add_page()
    pdf.title1("五、新品开发尺寸建议")

    pdf.title2("推荐首选尺寸方案")

    pdf.title3("第一优先级：160 x 200 cm")
    pdf.bullet("市场增速最快，定位中高端")
    pdf.bullet("舒适度 vs 空间的甜蜜点")
    pdf.bullet("建议床垫厚度 >= 14cm（与主流竞品形成差异化）")
    pdf.bullet("目标售价段：EUR 800-2,000（中端）")

    pdf.title3("第二优先级：140 x 200 cm")
    pdf.bullet("走量主力，市场最大")
    pdf.bullet("建议厚度 >= 12cm（守住舒适门槛即可）")
    pdf.bullet("目标售价段：EUR 400-1,200（走量）")

    pdf.title2("差异化竞争策略建议")

    pdf.simple_table(
        ["策略方向", "说明"],
        [
            ["床垫厚度突破", "多数竞品10-12cm，如能做到14-16cm配合优质折叠机构，将是核心卖点"],
            ["模块化尺寸", "同一底座兼容140/160两种床垫宽度，降低模具成本"],
            ["长度差异化", "欧洲平均身高增长趋势下，210cm 长度可能成为新卖点（尚无品牌占据此定位）"],
            ["折叠便利性", "单手5秒开合的机构体验是溢价关键"],
            ["环保认证", "EU Green Deal 趋势下，OEKO-TEX/FSC 认证是进入中高端渠道的入场券"],
        ],
        [35, 155]
    )

    pdf.title2("需规避的坑")
    pdf.simple_table(
        ["风险", "说明"],
        [
            ["床垫厚度 < 10cm", "舒适度评价会崩，退货率飙升"],
            ["非标尺寸（如 150x200）", "床品难配，消费者不敢买"],
            ["180x200 作为主打", "市场太窄，搬动困难，渠道费用高"],
            ["忽视 200cm 长度", "南欧老款190cm正在被淘汰，新品做190cm是走回头路"],
        ],
        [38, 152]
    )

    # ===========================
    # SECTION 6: COMPETITOR BENCHMARK
    # ===========================
    pdf.add_page()
    pdf.title1("六、竞品参数速查")
    pdf.body_text("以下为市场验证过的产品参数，供新品开发对标参考：")

    pdf.simple_table(
        ["品牌型号", "成床尺寸", "床垫厚度", "类型", "参考价"],
        [
            ["IKEA GRONLID", "140x200", "12cm", "拉出式", "EUR 700"],
            ["IKEA FRIHETEN", "144x199", "-", "拉出式+存储", "EUR 600"],
            ["IKEA SODERHAMN", "156x195", "-", "模块化", "EUR 800"],
            ["Easy Living Fox (NL)", "140-180x200", "-", "高端", "EUR 3,770+"],
            ["Milano Bedding (IT)", "140/160/180x200", "-", "拆装式", "EUR 1,000+"],
            ["Furl (UK)", "多种尺寸", "18cm", "高端弹簧", "GBP 1,500+"],
        ],
        [43, 38, 25, 40, 44]
    )

    # FINAL SUMMARY
    pdf.ln(8)
    pdf.set_draw_color(25, 60, 120)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)
    pdf.set_font("FZLT", "B", 12)
    pdf.set_text_color(25, 60, 120)
    pdf.cell(0, 8, "总结", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("FZLT", "", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.body_text(
        "欧洲沙发床成床尺寸的核心规律："
        "140x200 走量、160x200 走质，"
        "床垫厚度守住12cm底线、争14cm+为卖点。"
        "建议新品以 160x200 x 14cm+ 作为差异化切入点。"
    )

    # Side-by-side comparison
    pdf.title2("核心尺寸对比总结")
    pdf.simple_table(
        ["尺寸", "人气排名", "最佳适用场景", "推荐房间"],
        [
            ["140x200", "#1 最常见", "小户型、偶尔客人、预算有限", ">= 12m2"],
            ["160x200", "#1 情侣首选", "常规客用、主床替代、舒适优先", ">= 14m2"],
            ["180x200", "#3 细分", "大空间、每日用、豪华酒店级", ">= 16m2"],
        ],
        [28, 38, 75, 39]
    )

    # Save
    output_dir = r"F:\工作文件\Test20260506"
    output_path = os.path.join(output_dir, "EU_SofaBed_Size_Report_202605.pdf")
    pdf.output(output_path)
    print(f"PDF 生成成功: {output_path}")
    return output_path


if __name__ == "__main__":
    build_report()
