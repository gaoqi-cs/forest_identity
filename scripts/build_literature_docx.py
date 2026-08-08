from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT_ROOT / "docs" / "林火识别文献综述与系统方案.docx"
CURRENT_DOCUMENT: Document | None = None

PAPERS = [
    {
        "id": "L01", "authors": "B. Ugur Toreyin, Yigithan Dedeoglu, Ugur Gudukbay, A. Enis Cetin",
        "year": "2006", "title": "Computer vision based method for real-time fire and flame detection",
        "venue": "Pattern Recognition Letters, 27(1), 49-58", "doi": "10.1016/j.patrec.2005.06.015",
        "kind": "视频/传统视觉", "summary": "提出面向实时火焰检测的计算机视觉方法，是从人工特征走向自动化视觉预警的早期代表工作。",
        "method": "以视频图像中的火焰视觉特征为对象进行实时判别。",
        "result": "Crossref 公开元数据未提供摘要中的定量指标；应以原文实验部分核查指标与数据集。",
        "limit": "依赖手工视觉线索，易受日落、灯光和高饱和背景干扰。",
        "takeaway": "本系统保留可解释像素基线用于流程验证，但不把它描述为深度学习识别模型。",
    },
    {
        "id": "L02", "authors": "Pasquale Foggia, Alessia Saggese, Mario Vento", "year": "2015",
        "title": "Real-Time Fire Detection for Video-Surveillance Applications Using a Combination of Experts Based on Color, Shape, and Motion",
        "venue": "IEEE Transactions on Circuits and Systems for Video Technology, 25(9), 1545-1556", "doi": "10.1109/TCSVT.2015.2392531",
        "kind": "视频/多特征融合", "summary": "将颜色、形状和运动专家组合，用于视频监控中的实时火灾检测。",
        "method": "多专家融合：颜色、形态和时序运动共同约束候选区域。",
        "result": "Crossref 公开元数据未提供摘要中的定量指标；原文的测试场景与误报定义需在复现实验前单独核对。",
        "limit": "依赖视频时序；单张图片无法提供运动证据。",
        "takeaway": "本系统把单图识别与后续视频帧一致性校验设计为可分离能力，避免把单帧结果当作最终告警。",
    },
    {
        "id": "L03", "authors": "Khan Muhammad, Jamil Ahmad, Sung Wook Baik", "year": "2018",
        "title": "Early fire detection using convolutional neural networks during surveillance for effective disaster management",
        "venue": "Neurocomputing, 288, 30-42", "doi": "10.1016/j.neucom.2017.04.083",
        "kind": "视频/CNN", "summary": "将卷积神经网络用于监控场景的早期火灾检测，代表了从规则特征向端到端特征学习的转变。",
        "method": "以 CNN 从监控图像中学习火灾相关视觉表示。",
        "result": "Crossref 公开元数据未提供摘要中的定量指标；本文献用于方法演进分析，不把未核验数值写入本报告。",
        "limit": "模型表现受训练样本的场景、成像距离和负样本覆盖度影响。",
        "takeaway": "系统以检测器接口隔离模型服务，便于将经本地数据验证的 CNN/YOLO 权重替换进来。",
    },
    {
        "id": "L04", "authors": "Andrew J. Dunnings, Toby P. Breckon", "year": "2018",
        "title": "Experimentally Defined Convolutional Neural Network Architecture Variants for Non-Temporal Real-Time Fire Detection",
        "venue": "2018 25th IEEE International Conference on Image Processing (ICIP), 1558-1562", "doi": "10.1109/ICIP.2018.8451657",
        "kind": "单帧/CNN", "summary": "比较面向非时序、实时火灾检测的 CNN 架构变体，直接对应单张图像识别场景。",
        "method": "实验性设计并比较紧凑 CNN 架构，目标是在不依赖视频运动的条件下实现实时检测。",
        "result": "Crossref 公开元数据未提供摘要中的定量指标；部署前应以同一数据划分重新比较速度、精度与误报。",
        "limit": "非时序模型难以利用烟雾扩散、火焰闪烁等动态信息。",
        "takeaway": "为本项目的图片上传入口提供了单帧模型路线；地图事件仍须标记为待人工复核。",
    },
    {
        "id": "L05", "authors": "Chi Yuan, Youmin Zhang, Zhixiang Liu", "year": "2015",
        "title": "A survey on technologies for automatic forest fire monitoring, detection, and fighting using unmanned aerial vehicles and remote sensing techniques",
        "venue": "Canadian Journal of Forest Research, 45(7), 783-792", "doi": "10.1139/cjfr-2014-0347",
        "kind": "综述/UAV", "summary": "系统梳理无人机与遥感技术在林火监测、检测和处置中的应用，并讨论图像稳像、协同控制等工程问题。",
        "method": "文献综述，按 UAV 系统架构、检测、诊断、预测与协同控制组织。",
        "result": "强调无人机的机动范围和人员安全优势，同时指出实际应用中的稳定性、协同与任务组织问题。",
        "limit": "综述不等于可直接迁移的检测模型，且飞行平台受天气、续航和监管约束。",
        "takeaway": "本系统把经纬度和图像结果绑定，为后续接入无人机航点、航迹与视频流预留数据接口。",
    },
    {
        "id": "L06", "authors": "Zhentian Jiao et al.", "year": "2019",
        "title": "A Deep Learning Based Forest Fire Detection Approach Using UAV and YOLOv3",
        "venue": "2019 1st International Conference on Industrial Artificial Intelligence (IAI), 1-5", "doi": "10.1109/ICIAI.2019.8850815",
        "kind": "UAV/YOLOv3", "summary": "将 YOLOv3 用于无人机林火图像检测，展示目标检测框架与机载采集场景的结合。",
        "method": "采用 UAV 图像和 YOLOv3 目标检测流程输出火情区域。",
        "result": "Crossref 公开元数据未提供摘要中的定量指标；论文用于确认 YOLO 目标检测路线的真实出处。",
        "limit": "无人机视角、飞行高度和小目标比例会改变数据分布，不能直接套用地面相机权重。",
        "takeaway": "后端支持接入真实 YOLO 权重，并以标准 bbox/置信度结构返回，便于替换不同机载模型。",
    },
    {
        "id": "L07", "authors": "Panagiotis Barmpoutis et al.", "year": "2020",
        "title": "A Review on Early Forest Fire Detection Systems Using Optical Remote Sensing",
        "venue": "Sensors, 20(22), 6442", "doi": "10.3390/s20226442",
        "kind": "综述/光学遥感", "summary": "综述地基、机载和星载三类光学遥感早期预警系统，以及火焰和烟雾检测算法。",
        "method": "按观测平台与算法类别归纳系统优劣。",
        "result": "明确三类系统各有覆盖范围、分辨率、时效性与环境适应性权衡。",
        "limit": "光学系统会受云、雾、遮挡、光照和观测频率影响。",
        "takeaway": "系统架构采用图像检测、地图定位、事件管理的分层设计，使地面、无人机和卫星结果可进入同一事件流。",
    },
    {
        "id": "L08", "authors": "Renjie Xu et al.", "year": "2021",
        "title": "A Forest Fire Detection System Based on Ensemble Learning",
        "venue": "Forests, 12(2), 217", "doi": "10.3390/f12020217",
        "kind": "图像/集成学习", "summary": "集成 YOLOv5、EfficientDet 和 EfficientNet；检测器关注局部目标，分类器补充全局信息以降低误报。",
        "method": "两类目标检测器与一个全局分类器进行决策融合。",
        "result": "作者报告检测性能提高 2.5% 至 10.9%，误报降低 51.3%，且未增加额外延迟。",
        "limit": "结果依赖作者自建数据集和融合策略，跨区域泛化仍须单独验证。",
        "takeaway": "本系统将检测器和事件复核解耦；后续可把多模型投票实现为独立模型服务，而不是堆叠在前端。",
    },
    {
        "id": "L09", "authors": "Federico Guede-Fernandez et al.", "year": "2021",
        "title": "A Deep Learning Based Object Identification System for Forest Fire Detection",
        "venue": "Fire, 4(4), 75", "doi": "10.3390/fire4040075",
        "kind": "烟雾/目标检测", "summary": "针对烟柱检测，区分不同地平线距离的烟雾类别，并加入云与无标注图像作为干扰样本。",
        "method": "比较 RetinaNet 与 Faster R-CNN，并用数据增强和独立测试集验证。",
        "result": "最佳模型约 F1 80%、G-mean 80%、检测率 90%；在 24 段 HPWREN 烟雾序列中，起火到首个烟柱检测平均 6.3 分钟。",
        "limit": "烟雾与云、薄雾、工业排放相似，跨气象条件易产生误报。",
        "takeaway": "本系统在结果模型中保留 smoke 与 fire 两类，且要求界面呈现检测区域而非只给单一是否起火结论。",
    },
    {
        "id": "L10", "authors": "Ali Khan et al.", "year": "2022",
        "title": "DeepFire: A Novel Dataset and Deep Transfer Learning Benchmark for Forest Fire Detection",
        "venue": "Mobile Information Systems, 2022, 1-14", "doi": "10.1155/2022/5358359",
        "kind": "数据集/迁移学习", "summary": "发布 DeepFire 二分类数据集并以迁移学习建立基准，场景包含真实有火与无火森林图像。",
        "method": "1900 张彩色图像，火/无火各 950 张；比较多种传统分类器与 VGG19 迁移学习。",
        "result": "作者报告 VGG19 方案平均准确率 95%，Precision 95.7%，Recall 94.2%。",
        "limit": "是图像级二分类，不直接提供目标检测 bbox；样本规模和场景覆盖仍有限。",
        "takeaway": "可作为分类阶段的候选公开数据来源；若训练检测器，必须额外获得合规 bbox 标注并独立划分测试集。",
    },
    {
        "id": "L11", "authors": "Seyd Teymoor Seydi et al.", "year": "2022",
        "title": "Fire-Net: A Deep Learning Framework for Active Forest Fire Detection",
        "venue": "Journal of Sensors, 2022, 1-14", "doi": "10.1155/2022/8044390",
        "kind": "遥感/多模态", "summary": "Fire-Net 融合 Landsat-8 光学 RGB 与热红外信息，用于主动火与生物质燃烧检测。",
        "method": "残差卷积与可分离卷积块结合多模态遥感特征。",
        "result": "作者报告总体准确率 97.35%，并称对小型主动火具有较好检测能力。",
        "limit": "卫星重访周期与空间分辨率不同于实时地面相机，指标不可与单图视觉检测直接比较。",
        "takeaway": "架构预留多源观测字段；未来可把热红外/卫星结果作为独立证据源进入事件融合层。",
    },
    {
        "id": "L12", "authors": "Zhenyang Xue, Haifeng Lin, Fang Wang", "year": "2022",
        "title": "A Small Target Forest Fire Detection Model Based on YOLOv5 Improvement",
        "venue": "Forests, 13(8), 1332", "doi": "10.3390/f13081332",
        "kind": "图像/YOLOv5", "summary": "针对远距离小目标火情，改进 YOLOv5 的骨干、SPPFP、CBAM、超小目标检测层和 BiFPN。",
        "method": "采用迁移学习，并加强全局特征、注意力与多尺度特征融合。",
        "result": "作者报告自建小目标数据集的 mAP@0.5 提高 10.1%。",
        "limit": "自建小样本数据集的提升不保证迁移到其他相机、地形和季节。",
        "takeaway": "本系统的 YOLO 适配层应记录权重、数据集版本和评估命令，不能只展示一个模型文件。",
    },
    {
        "id": "L13", "authors": "Udaya Dampage et al.", "year": "2022",
        "title": "Forest fire detection system using wireless sensor networks and machine learning",
        "venue": "Scientific Reports, 12(1)", "doi": "10.1038/s41598-021-03882-9",
        "kind": "IoT/传感器网络", "summary": "提出面向热带森林的无线传感器网络和机器学习方案，关注供电、节点布设和现场环境耐受。",
        "method": "传感器节点、可充电电池与太阳能供电结合，配合机器学习回归模型。",
        "result": "作者称真实热带森林现场试验能以低于既有系统的延迟发出告警；摘要未给出统一数值。",
        "limit": "节点维护、通信覆盖和恶劣环境可靠性是部署瓶颈。",
        "takeaway": "地图事件模型可扩展 source_type 和传感器读数，以支持视觉与传感器联合研判。",
    },
    {
        "id": "L14", "authors": "Akmalbek Abdusalomov et al.", "year": "2023",
        "title": "An Improved Forest Fire Detection Method Based on the Detectron2 Model and a Deep Learning Approach",
        "venue": "Sensors, 23(3), 1512", "doi": "10.3390/s23031512",
        "kind": "图像/Detectron2", "summary": "在 5200 张自建标注图像上改进 Detectron2，强调昼夜和远距离小火的检测。",
        "method": "基于 Detectron2 进行深度学习目标检测，使用自建标注数据训练。",
        "result": "作者报告精度 99.3%。该指标仅适用于作者的自建数据与实验设置。",
        "limit": "高精度缺少跨数据集、跨地区对照时不能外推为通用能力。",
        "takeaway": "本系统采用可替换检测器协议，方便把 Detectron2、YOLO 等模型以统一输出接入并分别记录评估。",
    },
    {
        "id": "L15", "authors": "Mason Davis, Mohammad Shekaramiz", "year": "2023",
        "title": "Desert/Forest Fire Detection Using Machine/Deep Learning Techniques",
        "venue": "Fire, 6(11), 418", "doi": "10.3390/fire6110418",
        "kind": "图像/域适应", "summary": "针对现有数据集对荒漠特征覆盖不足的问题，构建 Utah Desert Fire，并比较 ResNet-50、Xception、SVM、MobileViT 等。",
        "method": "预训练特征提取、超参数搜索和受控火情无人机航拍数据。",
        "result": "作者报告改进 ResNet-50 在 Utah Desert Fire 达到 100% 检测准确率；改进 Xception 在 DeepFire 达到 99.221% 准确率。",
        "limit": "受控火和特定地区的数据分布与真实多样化林区不同，准确率不能作为本系统的默认指标。",
        "takeaway": "训练方案必须覆盖目标部署地的负样本、季节和背景；系统文档明确禁止复制外部论文指标作为本项目结果。",
    },
]


def set_font(run, name="Calibri", size=11, color=None, bold=None, italic=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:ascii"), name)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), name)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    table.autofit = False
    table_pr = table._tbl.tblPr
    tbl_w = table_pr.first_child_found_in("w:tblW")
    tbl_w.set(qn("w:w"), "9360")
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = OxmlElement("w:tblInd")
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")
    table_pr.append(tbl_ind)
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            cell.width = Inches(width / 1440)
            tc_w = cell._tc.tcPr.tcW
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)


def add_text(text, bold_label=None):
    if CURRENT_DOCUMENT is None:
        raise RuntimeError("文档尚未初始化")
    p = CURRENT_DOCUMENT.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.25
    if bold_label:
        label = p.add_run(f"{bold_label}：")
        set_font(label, bold=True, color="1F4D78")
    body = p.add_run(text)
    set_font(body)
    return p


def configure_styles(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = section.bottom_margin = Inches(1)
    section.left_margin = section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    for style_name, size, color, before, after in [
        ("Heading 1", 16, "2E74B5", 18, 10),
        ("Heading 2", 13, "2E74B5", 14, 7),
        ("Heading 3", 12, "1F4D78", 10, 5),
    ]:
        style = doc.styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run("林火识别文献综述与系统方案")
    set_font(run, size=9, color="667A70")
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("本科毕业设计资料 · 文献与系统方案")
    set_font(run, size=9, color="667A70")


def add_title(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(84)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("林火识别文献综述与系统方案")
    set_font(run, size=27, color="173D31", bold=True)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(30)
    run = p.add_run("真实文献核验、技术路线与可运行系统设计")
    set_font(run, size=13, color="537465")
    table = doc.add_table(rows=3, cols=2)
    set_table_geometry(table, [2700, 6660])
    values = [("文献数量", "15 篇，覆盖传统视觉、视频、无人机、遥感、传感器与深度学习"), ("核验时间", "2026-08-01；Crossref + OpenAlex 交叉核验"), ("使用边界", "仅供本科毕业设计研究与辅助研判，不替代现场确认或正式预警")]
    for row, (label, value) in zip(table.rows, values):
        shade(row.cells[0], "E8EEF5")
        label_run = row.cells[0].paragraphs[0].add_run(label)
        set_font(label_run, bold=True, color="1F4D78")
        value_run = row.cells[1].paragraphs[0].add_run(value)
        set_font(value_run)
    doc.add_page_break()


def build():
    global CURRENT_DOCUMENT
    doc = Document()
    CURRENT_DOCUMENT = doc
    configure_styles(doc)
    add_title(doc)

    doc.add_heading("1. 综述范围与核验方法", level=1)
    add_text("本综述围绕林火早期发现的视觉与多源感知技术，选取 2006 至 2023 年间具有正式 DOI 的论文。入选条件为：题名与林火/火焰/烟雾检测直接相关；出版信息可由 DOI 落地页核验；研究路径对图像识别、地图定位或多源事件融合有实际启示。", "范围")
    add_text("元数据首先通过 Crossref Works API 查询，再以 OpenAlex 作品记录核对题名、年份、载体与 DOI。发现 DOI 与题名不符的候选文献一律剔除。本报告不使用引用次数排名，也不把不同数据集、不同任务（分类、检测、遥感像元识别）的指标直接横向比较。", "核验规则")
    add_text("部分早期 IEEE/Elsevier 论文在 Crossref 元数据中不公开摘要或完整实验数字。对于这些论文，本报告只陈述能由题名和正式出版信息支持的方法方向，并在条目中明确标出需要阅读原文进一步核对，避免补写不可验证的数字。", "证据边界")

    doc.add_heading("2. 研究脉络与系统启示", level=1)
    table = doc.add_table(rows=1, cols=3)
    set_table_geometry(table, [1980, 3180, 4200])
    headers = ["研究路径", "代表文献", "对本系统的可落地启示"]
    for cell, text in zip(table.rows[0].cells, headers):
        shade(cell, "E8EEF5")
        run = cell.paragraphs[0].add_run(text)
        set_font(run, bold=True, color="1F4D78")
    for row_data in [
        ("传统视觉与视频", "L01-L04", "基线必须真实计算图像特征；视频时序能力与单图能力分开建模。"),
        ("无人机与遥感", "L05-L07、L11", "统一事件模型承载不同平台的图像、坐标、时间和证据来源。"),
        ("目标检测与集成", "L06、L08-L09、L12、L14", "通过检测器接口输出 bbox、类别、置信度；模型权重和评估独立管理。"),
        ("数据与部署", "L10、L13、L15", "记录数据许可、类别、划分和域差异；地图结果必须经过人工复核。"),
    ]:
        cells = table.add_row().cells
        for cell, text in zip(cells, row_data):
            run = cell.paragraphs[0].add_run(text)
            set_font(run, size=10)

    doc.add_heading("3. 系统总体方案", level=1)
    add_text("系统采用前后端分离和检测器可替换架构。Vue 3 前端负责上传、结果标注、地图和事件台账；FastAPI 后端负责编排、文件校验、模型调用、结果持久化和 CSV 导出；SQLAlchemy 提供 SQLite/ PostgreSQL 数据层抽象；Leaflet/OpenStreetMap 提供默认无密钥地图，高德地图 API 以适配器配置方式预留。", "分层架构")
    add_text("默认识别器是可复现的像素规则基线：它计算 RGB 颜色关系、饱和度、候选区域密度和网格连通区域，并按图片内容生成 bbox 与置信度。该基线用于证明接口确实执行图像计算，不宣称具有深度学习模型精度。配置真实、可追溯的 YOLO 权重后，系统可以切换到深度学习检测器。", "识别边界")
    add_text("事件从上传到闭环的流程是：图片与经纬度提交 -> 文件/参数校验 -> 识别器输出类别、bbox 和置信度 -> 标注图和结构化结果入库 -> 地图显示待复核事件 -> 人工确认或排除 -> CSV 导出。系统不自动触发官方火情预警。", "工作流")

    doc.add_heading("4. 文献逐篇精简", level=1)
    for paper in PAPERS:
        doc.add_heading(f"{paper['id']}  {paper['title']}", level=2)
        add_text(f"{paper['authors']} ({paper['year']}). {paper['venue']}. DOI: https://doi.org/{paper['doi']}", "书目信息")
        add_text(paper["kind"], "研究类型")
        add_text(paper["summary"], "核心内容")
        add_text(paper["method"], "方法")
        add_text(paper["result"], "主要结果")
        add_text(paper["limit"], "局限")
        add_text(paper["takeaway"], "本项目启示")

    doc.add_heading("5. 数据集、训练与实验建议", level=1)
    add_text("建议把 DeepFire（L10）作为图像级火/无火分类的候选公开数据来源之一，并单独审查其下载地址、许可、划分与引用要求。若论文目标是目标检测，不能把 DeepFire 的分类标签直接当作 bbox 标注；应使用具有明确标注许可的火焰/烟雾检测数据，或在合法来源图像上完成标注。", "数据")
    add_text("训练集、验证集、测试集必须按场景或时间防止近重复泄漏；至少报告 Precision、Recall、F1、mAP@0.5 和每张图片推理耗时。论文中的外部指标只能作为文献对比，不可复制为本系统实验结果。", "评估")
    add_text("实际部署时，应分别记录相机型号、视场、采样间隔、天气、昼夜、季节、地形和负样本类型。由 L09、L12、L15 可见，云雾、远距离小目标和跨地域背景会显著影响误报与漏报。", "场景泛化")

    doc.add_heading("6. 参考文献", level=1)
    for paper in PAPERS:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(f"{paper['authors']}. {paper['title']}. {paper['venue']}, {paper['year']}. DOI: https://doi.org/{paper['doi']}")
        set_font(run, size=10)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
