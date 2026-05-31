# -*- coding: utf-8 -*-
"""参考文献库（IEEE 风格）。
说明：为遵守“防杜撰”约束，本库分为两类——
  verified=True  : 我有较高把握真实存在的奠基性/代表性公开文献（个别卷期页码仍建议核实）。
  verified=False : 来源类别/占位条目，需作者据 IEEE Xplore / ScienceDirect / CNKI 等回填，标注“待核实”。
正文以短键 [R:key] 引用，构建时按出现顺序统一编号，IEEE 在文中以基线方括号编号 [n]。
lang: 'cn' 中文文献 / 'en' 外文文献。
IEEE 条目格式：作者(首字母缩写). "题名," 期刊/会议(缩写), vol. x, no. x, pp. xx-xx, 年.
"""

REFS = {
    # ---------------- 外文文献 (en) ----------------
    "groenendaal2000": dict(lang="en", verified=True,
        text='L. Groenendaal, F. Jonas, D. Freitag, H. Pielartzik, and J. R. Reynolds, "Poly(3,4-ethylenedioxythiophene) and its derivatives: Past, present, and future," Adv. Mater., vol. 12, no. 7, pp. 481-494, 2000.'),
    "kirchmeyer2005": dict(lang="en", verified=True,
        text='S. Kirchmeyer and K. Reuter, "Scientific importance, properties and growing applications of poly(3,4-ethylenedioxythiophene)," J. Mater. Chem., vol. 15, no. 21, pp. 2077-2088, 2005.'),
    "elschner2010": dict(lang="en", verified=True,
        text='A. Elschner, S. Kirchmeyer, W. Lovenich, U. Merker, and K. Reuter, PEDOT: Principles and Applications of an Intrinsically Conductive Polymer. Boca Raton, FL, USA: CRC Press, 2010.'),
    "both2015": dict(lang="en", verified=True,
        text='J. Both, "The modern era of aluminum electrolytic capacitors," IEEE Electr. Insul. Mag., vol. 31, no. 4, pp. 24-34, Jul./Aug. 2015.'),
    "weibull1951": dict(lang="en", verified=True,
        text='W. Weibull, "A statistical distribution function of wide applicability," J. Appl. Mech., vol. 18, no. 3, pp. 293-297, 1951.'),
    "wang2014_capreview": dict(lang="en", verified=True,
        text='H. Wang and F. Blaabjerg, "Reliability of capacitors for DC-link applications in power electronic converters-An overview," IEEE Trans. Ind. Appl., vol. 50, no. 5, pp. 3569-3578, Sep./Oct. 2014.'),
    "prokopowicz1969": dict(lang="en", verified=False,
        text='T. I. Prokopowicz and A. R. Vaskas, "Research and development, intrinsic reliability, subminiature ceramic capacitors," NTIS, Rep. ECOM-90705-F, 1969. (报告编号/年份待核实)'),
    "gasperi1996": dict(lang="en", verified=False,
        text='M. L. Gasperi, "Life prediction model for aluminum electrolytic capacitors," in Proc. IEEE IAS Annu. Meeting, 1996, pp. 1347-1351. (卷期页码待核实)'),
    "teverovsky_nepp": dict(lang="en", verified=False,
        text='A. Teverovsky, "Reliability of solid tantalum and polymer capacitors," NASA Electron. Parts Packag. (NEPP) Program, Tech. Rep. series. (具体报告编号与年份待核实)'),
    "liu_sampson_nepp": dict(lang="en", verified=False,
        text='D. Liu and M. J. Sampson, "Physics of failure and reliability of polymer aluminum and tantalum capacitors," NASA NEPP Program, Tech. Rep. series. (具体报告编号与年份待核实)'),
    "kemet_polymer": dict(lang="en", verified=False,
        text='KEMET Electronics Corp., "Polymer aluminum and polymer tantalum capacitors," Tech./Appl. Notes. (文档编号与年份待核实)'),
    "merker2006": dict(lang="en", verified=False,
        text='U. Merker, K. Wussow, W. Lovenich, et al., "New conducting polymer dispersions for solid electrolytic capacitors," in Proc. CARTS Europe, 2006. (页码待核实)'),
    "freeman_polymer": dict(lang="en", verified=False,
        text='Y. Freeman, et al., "Reliability and performance of polymer tantalum capacitors," KEMET/CARTS Tech. Paper. (出处/年份待核实)'),
    "yamamoto_pedot": dict(lang="en", verified=False,
        text='Studies on conductivity and thermal/humidity degradation of PEDOT-based solid electrolytic capacitor cathodes. (作者/出处待核实)'),
    "mclean_breakdown": dict(lang="en", verified=False,
        text='Classical works on dielectric breakdown mechanisms (intrinsic, thermal, electrochemical) in oxide and polymer dielectrics. (具体作者/出处待核实)'),
    "kroger_vink": dict(lang="en", verified=False,
        text='F. A. Kroger and H. J. Vink, "Relations between the concentrations of imperfections in crystalline solids," Solid State Phys., vol. 3, pp. 307-435, 1956. (页码待核实)'),
    "peck1986": dict(lang="en", verified=False,
        text='D. S. Peck, "Comprehensive model for humidity testing correlation," in Proc. IEEE Int. Rel. Phys. Symp. (IRPS), 1986, pp. 44-50. (页码待核实)'),
    "iec60384": dict(lang="en", verified=False,
        text='Fixed Capacitors for Use in Electronic Equipment-Generic and Sectional Specifications, IEC 60384 series. (具体分册与年份待核实)'),
    "jedec_jep": dict(lang="en", verified=False,
        text='JEDEC/EIA standards and publications on capacitor reliability and accelerated testing. (具体标准号与年份待核实)'),

    # ---------------- 中文文献 (cn) ----------------
    "cn_alreview": dict(lang="cn", verified=False,
        text='(中文综述) "铝电解电容器失效模式与失效机理研究进展," 电子元件与材料. (示例/待核实, 据 CNKI 回填作者、年、卷期、页码)'),
    "cn_polymer": dict(lang="cn", verified=False,
        text='(中文) "导电聚合物(PEDOT)固态铝电解电容器制备与可靠性研究," 学位论文/期刊. (示例/待核实, 据 CNKI/万方回填)'),
    "cn_mlcc": dict(lang="cn", verified=False,
        text='(中文) "贱金属电极多层陶瓷电容器(BME-MLCC)绝缘电阻退化与寿命评价," 电子元件与材料. (示例/待核实)'),
    "cn_film": dict(lang="cn", verified=False,
        text='(中文) "金属化聚丙烯薄膜电容器自愈特性与寿命研究," 电力电子技术. (示例/待核实)'),
    "cn_ta": dict(lang="cn", verified=False,
        text='(中文) "固体钽电容器失效分析与可靠性," 电子产品可靠性与环境试验. (示例/待核实)'),
    "cn_weibull": dict(lang="cn", verified=False,
        text='(中文) "基于 Weibull 分布的电容器加速寿命试验与失效率评估," 可靠性工程. (示例/待核实)'),
    "cn_esr": dict(lang="cn", verified=False,
        text='(中文) "固态铝电解电容器 ESR 退化机理与湿热可靠性研究," 电子元件与材料. (示例/待核实)'),
    "cn_accel": dict(lang="cn", verified=False,
        text='(中文) "电容器多应力加速寿命试验方法与激活能提取," 电子产品可靠性与环境试验. (示例/待核实)'),
}
