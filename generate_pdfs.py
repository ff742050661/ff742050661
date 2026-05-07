#!/usr/bin/env python
"""
生成两份调研报告PDF
1. 欧洲沙发床展开结构分布调研
2. 欧洲沙发床款式风格与外观趋势调研
"""

import os
from fpdf import FPDF

FONT_DIR = r"C:\Windows\Fonts"
FONT_REGULAR = os.path.join(FONT_DIR, "方正兰亭黑.TTF")
FONT_BOLD = os.path.join(FONT_DIR, "方正兰亭粗黑.TTF")

OUTPUT_DIR = r"F:\工作文件\Test20260506"


class ResearchPDF(FPDF):
    def __init__(self, title_text):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=25)
        self.add_font("FZLT", "", FONT_REGULAR)
        self.add_font("FZLT", "B", FONT_BOLD)
        self._title = title_text

    def header(self):
        if self.page_no() > 1:
            self.set_font("FZLT", "", 8)
            self.set_text_color(130, 130, 130)
            self.cell(0, 10, self._title, align="L")
            self.cell(0, 10, f"第 {self.page_no()} 页", align="R", new_x="LMARGIN", new_y="NEXT")
            self.line(10, 18, 200, 18)
            self.ln(5)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-15)
        self.set_font("FZLT", "", 7)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, "调研日期：2026年5月 | 基于网络公开信息整理", align="C")

    def h1(self, text):
        self.set_font("FZLT", "B", 16)
        self.set_text_color(25, 60, 120)
        self.cell(0, 12, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(25, 60, 120)
        self.line(10, self.get_y() + 1, 200, self.get_y() + 1)
        self.ln(6)

    def h2(self, text):
        self.set_font("FZLT", "B", 13)
        self.set_text_color(40, 80, 150)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def h3(self, text):
        self.set_font("FZLT", "B", 11)
        self.set_text_color(60, 60, 60)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body(self, text):
        self.set_font("FZLT", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet(self, text, indent=15):
        self.set_x(self.get_x() + indent)
        self.set_font("FZLT", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(190 - indent, 5.5, f"- {text}")
        self.ln(0.5)

    def table(self, headers, rows, col_widths=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)

        self.set_font("FZLT", "B", 9)
        self.set_fill_color(25, 60, 120)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 8, h, border=1, fill=True, align="C")
        self.ln()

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
                # Handle possible multi-line text
                lines = self.multi_cell(col_widths[i], 6, str(cell_text), dry_run=True, output="LINES")
                max_lines = max(max_lines, len(lines))

            row_height = max(6 * max_lines, 7)
            y_before = self.get_y()
            x_start = self.get_x()

            if y_before + row_height > self.h - 25:
                self.add_page()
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

    def note_box(self, text):
        self.set_fill_color(240, 245, 255)
        self.set_draw_color(25, 60, 120)
        y = self.get_y()
        if y + 15 > self.h - 25:
            self.add_page()
            y = self.get_y()
        self.rect(12, y, 186, 15, style="DF")
        self.set_xy(15, y + 2)
        self.set_font("FZLT", "", 9)
        self.set_text_color(60, 60, 60)
        self.multi_cell(180, 5, text)
        self.ln(4)


def build_report1():
    """欧洲沙发床展开结构分布调研"""
    pdf = ResearchPDF("欧洲沙发床展开结构分布调研")

    # Cover
    pdf.add_page()
    pdf.ln(50)
    pdf.set_font("FZLT", "B", 24)
    pdf.set_text_color(25, 60, 120)
    pdf.cell(0, 15, "欧洲沙发床展开结构分布调研", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_font("FZLT", "", 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, "European Sofa Bed Mechanism Market Research", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.set_draw_color(25, 60, 120)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(15)
    pdf.set_font("FZLT", "", 11)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "调研日期：2026年5月", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "数据来源：网络公开信息整合", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "类别：市场调研 / 产品规划", align="C", new_x="LMARGIN", new_y="NEXT")

    # Section 1
    pdf.add_page()
    pdf.h1("一、欧洲沙发床主要展开结构类型")
    pdf.body("欧洲沙发床的展开结构主要分为以下三种类型：")

    pdf.h2("1. 拉出式（Pull-out / Trundle）")
    pdf.bullet("座垫下方拉出第二层床架，床垫通常折叠在内部")
    pdf.bullet("舒适度较好，床垫可做得更厚（10-18cm）")
    pdf.bullet("代表产品：IKEA GRONLID、FRIHETEN、NYHAMN")
    pdf.bullet("优点：睡眠体验接近标准床，适合中高频使用")
    pdf.bullet("缺点：结构较复杂，重量较大，展开需要前方空间")

    pdf.h2("2. 点击式（Click-Clack / 倾翻式）")
    pdf.bullet("靠背直接放倒形成床面，结构最简单")
    pdf.bullet("成本低、重量轻，适合中低频使用")
    pdf.bullet("代表产品：IKEA 部分入门款，法国品牌大量采用")
    pdf.bullet("优点：结构简单、价格低、操作快捷")
    pdf.bullet("缺点：床垫通常较薄（8-12cm），舒适度受限")

    pdf.h2("3. 书折叠式（Book-fold）及其他复杂机构")
    pdf.bullet("座垫翻起后像翻书一样展开成完整床面")
    pdf.bullet("结构更复杂，成床体验最接近标准床")
    pdf.bullet("集中在高端品牌（Furl、Milano Bedding 等）")
    pdf.bullet("优点：舒适度最高，床垫可做到18cm+")
    pdf.bullet("缺点：成本高，结构复杂，沙发形态可能较厚重")

    # Section 2
    pdf.add_page()
    pdf.h1("二、各类结构市场占比估算")
    pdf.body("由于各市场研究机构未公开发布沙发床按展开结构的精确销售数据，以下比例为基于品牌产品线分析、行业报告标题分类及电商数据的综合交叉推算。")

    pdf.table(
        ["结构类型", "估算占比", "主力价格段", "主要特点"],
        [
            ["拉出式（Pull-out）", "45-55%", "EUR 400-1,500（中端）", "舒适度好，线下渠道主流"],
            ["点击式（Click-Clack）", "30-40%", "EUR 200-800（入门-中端）", "结构简单，电商增长快"],
            ["书折叠式/其他", "10-20%", "EUR 800-3,000+（中高端）", "舒适度最高，集中高端品牌"],
        ],
        [48, 25, 47, 70]
    )

    pdf.note_box("注：占比数据为推算值。DataHorizzon Research 等机构将沙发床市场按 Pull-Out / Click-Clack / Futon 三类划分并含欧洲区域数据，但详细数字在付费报告中。")

    # Section 3
    pdf.h1("三、IKEA 产品线结构分布参考")
    pdf.body("IKEA 在欧洲沙发床市场占有率极高（尤其在入门到中端价位段），其产品结构分布具有重要参考价值：")

    pdf.table(
        ["系列", "展开结构", "尺寸", "大致价位"],
        [
            ["LYCKSELE", "拉出式", "单人/双人", "入门（EUR 200-350）"],
            ["GRONLID", "拉出式", "140x200", "中端（EUR 600-800）"],
            ["FRIHETEN", "拉出式+储物", "144x199", "中端（EUR 550-750）"],
            ["SODERHAMN", "模块化/翻折式", "156x195", "中端（EUR 700-1,000）"],
            ["NYHAMN", "拉出式+弹簧床垫", "双人", "中高端（EUR 800-1,200）"],
            ["BEDDINGE", "拉出式/翻折式", "双人", "中端"],
        ],
        [32, 50, 38, 70]
    )

    pdf.body("从 IKEA 产品线看，拉出式（Pull-out）在数量上占据绝对主导。")

    # Section 4
    pdf.add_page()
    pdf.h1("四、分国家/地区结构偏好差异")
    pdf.body("不同欧洲国家对展开结构类型的偏好存在明显差异：")

    pdf.table(
        ["国家/地区", "偏好的结构", "原因"],
        [
            ["法国", "Click-Clack 接受度高", "法国品牌（如 lamaisonconvertible）大量推广 clic-clac，消费者认知成熟"],
            ["英国", "Pull-out 占主流", "DFS、John Lewis 等主要零售商以 Pull-out 为主力产品"],
            ["德国", "两种并存", "Kaiser Mobel 等提供多种机构类型，消费者重视功能性"],
            ["北欧", "Pull-out 为主", "强调功能性和日常使用频率，偏好厚床垫"],
            ["南欧（意/西）", "Click-Clack + 拉出式", "价格敏感度较高，Click-Clack 在入门价位占优"],
        ],
        [35, 45, 110]
    )

    # Section 5
    pdf.h1("五、市场趋势")
    pdf.h2("拉出式（Pull-out）")
    pdf.bullet("仍然占据最大市场份额，但增速相对放缓")
    pdf.bullet("趋势：从简单的金属框架向集成弹簧床垫升级（如 IKEA NYHAMN 采用袋装弹簧）")
    pdf.bullet("发展趋势：更薄的折叠厚度、更轻松的展开操作")

    pdf.h2("点击式（Click-Clack）")
    pdf.bullet("在电商渠道快速增长（结构简单，适合平板包装和消费者自组装）")
    pdf.bullet("趋势：Click-Clack 产品在保持价格优势的同时提升床垫厚度（从8cm→12cm）")
    pdf.bullet("在法国和南欧市场尤为受欢迎")

    pdf.h2("书折叠式（Book-fold）")
    pdf.bullet("在小众高端市场稳定增长")
    pdf.bullet("趋势：配合电动展开机构，成为高端智能家居的一部分")
    pdf.bullet("主要品牌：Furl（英国，床垫可做到18cm）、Milano Bedding（意大利）")

    pdf.ln(4)
    pdf.note_box("核心结论：拉出式仍占主流（45-55%），Click-Clack 在电商渠道快速增长，Book-fold 在高端市场稳定增长。不同国家偏好差异明显，法国民众对 Click-Clack 接受度最高。")

    # Sources
    pdf.add_page()
    pdf.h1("六、数据来源")
    pdf.bullet("DataHorizzon Research - Sofa Beds Market Report (2025-2033)")
    pdf.bullet("HTF Market Insights - Sleeper Sofa Market (2020-2033)")
    pdf.bullet("6W Research - Europe Folding Bed Market (2025-2031)")
    pdf.bullet("WiseGuyReports - Global Sofa Bed Market Research Report")
    pdf.bullet("IKEA 欧洲官网产品线分析")
    pdf.bullet("DFS (UK) - Sofa Bed Buying Guide")
    pdf.bullet("lamaisonconvertible.fr (France) - 法国市场博客")
    pdf.bullet("Kaiser Mobel (Germany) - 德国产品信息")

    # Save
    path = os.path.join(OUTPUT_DIR, "欧洲沙发床展开结构分布调研.pdf")
    pdf.output(path)
    print(f"PDF 1 生成成功: {path}")
    return path


def build_report2():
    """欧洲沙发床款式风格与外观趋势调研"""
    pdf = ResearchPDF("欧洲沙发床款式风格与外观趋势调研")

    # Cover
    pdf.add_page()
    pdf.ln(50)
    pdf.set_font("FZLT", "B", 24)
    pdf.set_text_color(25, 60, 120)
    pdf.cell(0, 15, "欧洲沙发床款式风格与外观趋势调研", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_font("FZLT", "", 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, "European Sofa Bed Design Style & Trend Research", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.set_draw_color(25, 60, 120)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(15)
    pdf.set_font("FZLT", "", 11)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "调研日期：2026年5月", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "数据来源：2025米兰家具展/斯德哥尔摩设计周/品牌发布信息", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "类别：市场调研 / 产品规划", align="C", new_x="LMARGIN", new_y="NEXT")

    # Section 1
    pdf.add_page()
    pdf.h1("一、欧洲沙发床整体设计风格地图")
    pdf.body("欧洲沙发床的设计风格呈现明显的\"南北分化 + 北欧主导\"的格局：")

    pdf.h2("北欧风格（丹麦/瑞典/挪威）— 市场主导风格")
    pdf.body("覆盖 IKEA、BoConcept、Muuto、HAY、Bolia 等主力品牌，是欧洲沙发床最大的风格流派。")
    pdf.bullet("整体特征：简约线条、浅色木腿、圆润但克制的廓形")
    pdf.bullet("颜色：米白、燕麦色、浅灰、鼠尾草绿 — 中性色盘占绝对主导")
    pdf.bullet("面料：亚麻纹理、棉麻混纺、细腻针织布 — 强调触感和自然质感")
    pdf.bullet("腿部：外露的锥形木腿或金属细腿，视觉上\"轻量化\"")
    pdf.bullet("核心关键词：hygge（温馨舒适）、功能主义、less is more")

    pdf.h2("南欧风格（意大利/法国）— 高端/设计驱动")
    pdf.body("覆盖 Minotti、Poliform、Tacchini、Zanotta、Milano Bedding、Cassina 等品牌，集中在高端市场。")
    pdf.bullet("整体特征：雕塑感造型、更饱满的填充感、更强的视觉冲击力")
    pdf.bullet("颜色：更深沉或更大胆 — 芥末黄、陶土红、墨绿、深蓝及高级灰调")
    pdf.bullet("面料：天鹅绒、绗缝面料、皮质 — 更奢华，强调光泽和纹理反差")
    pdf.bullet("腿部：常隐藏底座设计或金属几何支架，视觉上\"悬浮\"或\"落地\"")
    pdf.bullet("核心关键词：la dolce vita、雕塑感、材质碰撞")

    pdf.h2("其他细分风格")
    pdf.table(
        ["风格", "特点", "主要市场"],
        [
            ["Japandi（日式北欧）", "极简+温暖，低饱和色，自然材料过渡", "快速增长，跨市场趋势"],
            ["德式功能主义", "方正线条，强调收纳和实用性", "德国/奥地利/瑞士"],
            ["复古/中古风", "圆润翼背、干邑色皮、金色金属脚", "小众增长，主要在英法"],
            ["极简主义", "纯色块、无腿落地、隐藏式展开机构", "高端市场，意大利品牌为主"],
        ],
        [45, 75, 70]
    )

    # Section 2
    pdf.add_page()
    pdf.h1("二、2025-2026 造型趋势")
    pdf.h2("趋势一：\"软雕塑\"取代\"方正盒子\"")
    pdf.body("2024-2025 年欧洲各大家具展（米兰 Salone、斯德哥尔摩设计周、布鲁塞尔家具展）最明显的变化：")
    pdf.bullet("圆角化 — 沙发和沙发床边角从直角变成圆润的弧线，扶手越来越薄、越来越柔和")
    pdf.bullet("填充感 — 外观\"胖嘟嘟\"的鼓包填充感，如 Tacchini \"Butter\" 系列（被形容为\"像一块黄油\"）")
    pdf.bullet("悬空感 — 底座抬高，底部留空或内缩，产品看起来漂浮在地面上")
    pdf.bullet("无扶手或低扶手 — 越来越多沙发床设计成无扶手或超低扶手形态，强调\"从坐到卧\"的流畅转换")

    pdf.h2("趋势二：沙发床\"沙发化\"")
    pdf.body("欧洲沙发床的设计正在刻意模糊\"这是一张沙发床\"的身份：")
    pdf.bullet("以前的沙发床一眼就能看出（笨重靠背、明显缝隙、折叠机构外露）")
    pdf.bullet("现在的趋势：沙发床看起来就是一张普通沙发，只有演示时才知道它能变床")
    pdf.bullet("更平整的座垫线条、更隐蔽的展开结构、更标准的沙发比例")
    pdf.bullet("这对展会展示的启示：需要通过软装（毯子、枕头、床品）来提示功能属性")

    # Section 3
    pdf.h1("三、2025 面料趋势")
    pdf.body("触感压倒一切 — 这是当前欧洲软体家具最重要的趋势。")

    pdf.table(
        ["面料类型", "流行度", "特点", "典型应用场景"],
        [
            ["Boucle（圈圈呢）", "非常高", "肌理感强，温暖，耐用", "北欧中高端品牌首选"],
            ["天鹅绒（Velvet）", "高", "有纹理的 crushed velvet 回归", "南欧品牌/高端系列"],
            ["亚麻/亚麻混纺", "高", "天然皱感，松弛感", "北欧品牌（IKEA/HAY/Muuto）"],
            ["绗缝/缝线工艺", "增长中", "菱格绗缝、平行线条是重要细节", "替代光面的差异化选择"],
            ["双色/混色纱", "增长中", "单色但深浅交织，视觉丰富耐脏", "电商渠道高频应用"],
        ],
        [42, 30, 62, 56]
    )

    # Section 4
    pdf.add_page()
    pdf.h1("四、2025 颜色趋势")
    pdf.body("欧洲沙发床的主流色盘正在从\"冷灰\"转向\"暖色\"：")

    pdf.table(
        ["色系", "具体颜色", "市场占比", "应用场景"],
        [
            ["暖中性色（绝对主流）", "燕麦色、奶油色、沙色、暖灰", "约60%+", "全品牌覆盖，基础款主力"],
            ["大地色系（增长快）", "陶土、锈红、橄榄绿、巧克力棕", "约15-20%", "中高端品牌做色彩差异化"],
            ["柔和深色（新兴）", "鼠尾草绿、灰蓝、石墨灰", "约10-15%", "替代传统黑色/深灰"],
            ["强调色（点缀用）", "芥末黄、砖红、深蓝", "约5-10%", "电商渠道\"限量色\"策略"],
        ],
        [42, 58, 25, 65]
    )

    pdf.h2("面料拼接/撞色趋势")
    pdf.body("一个增长迅速的细节趋势：沙发床座垫和靠背采用不同颜色或面料。")
    pdf.bullet("主体用亚麻（中性色），靠垫用天鹅绒（强调色）")
    pdf.bullet("外侧用深色耐磨面料，内侧用浅色柔软面料")
    pdf.bullet("这种\"双面设计\"既增加视觉层次感，也暗示产品功能的双重性（坐/卧）")

    # Section 5
    pdf.h1("五、腿部/底座趋势")
    pdf.body("腿部设计已成为沙发床风格识别的重要元素：")
    pdf.bullet("北欧路线：锥形木腿（橡木或胡桃木），暴露在外，成为设计特征")
    pdf.bullet("意式路线：金属 U 型框架腿，或完全隐藏底座的\"落地式\"")
    pdf.bullet("新兴路线：木质+金属混搭腿，增加细节感")
    pdf.bullet("关键转折：越来越多的品牌将腿部作为风格标志，而非功能性附属")

    # Section 6
    pdf.add_page()
    pdf.h1("六、不同价位段的风格分化")

    pdf.table(
        ["价位段", "风格特征", "代表品牌"],
        [
            ["入门（<EUR 500）", "简约基础款，颜色单一，涤纶/棉麻混纺", "IKEA LYCKSELE"],
            ["中端（EUR 500-1,200）", "北欧风为主，木腿+中性色+Boucle/亚麻", "IKEA NYHAMN、DFS"],
            ["中高端（EUR 1,200-2,500）", "设计感更强，模块化可定制，面料更考究", "Bolia、BoConcept、Milano Bedding"],
            ["高端（>EUR 2,500）", "雕塑感造型，材质混搭，意大利设计驱动", "Minotti、Poliform、Tacchini、Zanotta"],
        ],
        [42, 73, 75]
    )

    # Section 7
    pdf.h1("七、总结与展会设计启示")

    pdf.h2("核心趋势总结")
    pdf.bullet("北欧风格（简约+浅色+木腿）是欧洲沙发床的\"默认风格\"，覆盖最大市场份额")
    pdf.bullet("颜色从冷灰全面转向暖色 — 燕麦色、陶土色、橄榄绿是2025-2026的关键词")
    pdf.bullet("Boucle 面料持续流行，触感是消费者选购的重要决策因素")
    pdf.bullet("沙发床正在\"沙发化\" — 外观越来越不像沙发床，展开机构的隐蔽性是设计重点")

    pdf.h2("对展会软装设计的启示")
    pdf.bullet("如果你的产品是北欧风（浅色/木腿），展位应强化自然材料和暖色氛围")
    pdf.bullet("如果你的产品是意式风（雕塑感/深色），展位需要留白更多，强调产品本身的造型")
    pdf.bullet("面料触感是核心卖点，展位应设置\"可触摸\"的展示方式（开放式陈列）")
    pdf.bullet("需要通过软装提示产品的沙发床功能属性 — 因为设计趋势本身就是\"看起来不像沙发床\"")

    # Sources
    pdf.add_page()
    pdf.h1("八、数据来源")
    pdf.bullet("Salone del Mobile 2025 (Milan Design Week) - 设计趋势报道")
    pdf.bullet("Stockholm Furniture Fair 2025 - 斯德哥尔摩设计周")
    pdf.bullet("IKEA STOCKHOLM 2025 系列发布 - Japandi 风格方向")
    pdf.bullet("BoConcept AW25 Collection - Modern Serenity")
    pdf.bullet("Tacchini \"Butter\" Modular Sofa - 软雕塑趋势代表")
    pdf.bullet("Muuto 2025 新品发布")
    pdf.bullet("Bolia 模块化沙发秋冬2025系列")
    pdf.bullet("Lamaisonconvertible.fr - 法国市场趋势分析")
    pdf.bullet("CCR-Mag - 现代沙发床面料与色彩趋势")
    pdf.bullet("FibreGuard - 2025 软体家具面料趋势报告")
    pdf.bullet("Snøhetta x Citterio \"Borealis\" 模块化系列 - Wallpaper")
    pdf.bullet("Houzz - 7 Trends from the 2025 Milan Furniture Fair")

    # Save
    path = os.path.join(OUTPUT_DIR, "欧洲沙发床款式风格与外观趋势调研.pdf")
    pdf.output(path)
    print(f"PDF 2 生成成功: {path}")
    return path


if __name__ == "__main__":
    p1 = build_report1()
    p2 = build_report2()
    print(f"\n两份报告已生成：")
    print(f"  1. {p1}")
    print(f"  2. {p2}")
