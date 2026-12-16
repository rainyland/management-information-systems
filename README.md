# 管理信息系统 · 考点版

只覆盖老师划定的考点。单文件站点，章节靠地址栏 hash 切换（与概率论、管理统计学同一套结构）。

在线地址：<https://rainyland.github.io/management-information-systems/>
模拟卷一：<https://rainyland.github.io/management-information-systems/exams/模拟卷一.html>

## 章节与考点

| 章节 | 地址 | 本章只考 |
| --- | --- | --- |
| 第一章 计算机基础 | `#ch1` | 摩尔定律、五大部件、运算器/控制器、存储器与内存、边缘计算、冯·诺依曼 |
| 第二·三章 企业与战略 | `#ch2` | 企业基本要素、业务流程四要素、战略四要素、MIS 与流程的关系 |
| 第六章 数据库 | `#ch6` | DB / DBMS / DBS、NameNode / DataNode |
| 第七章 数据挖掘 | `#ch7` | 定义、方法、步骤、关联规则 / 分类 / 聚类 |
| 第八章 应用实例 | `#ch8` | ERP、SCM、CRM、业财税审一体化、大数据分析、AI 客服与推荐 |
| 第十章 决策 | `#ch10` | 决策定义与分类、四阶段、DSS |
| 第十一章 MIS 与典型系统 | `#ch11` | 广义/狭义 MIS、TPS→MIS→DSS→ESS、MRP→MRP Ⅱ→ERP、CRM |

第四、五、九章不在考试范围，站点里没有这几章；地址栏输入 `#ch4` 会自动回到第一章。

## 试卷

`exams/模拟卷一.html`：单选 15×2、多选 5×3、判断 10×1、填空 10×1、简答 4×5、案例 1×15，共 100 分。
答案与解析在卷末折叠区，点开才显示；打印时答案另起一页。

## 文件结构

```
源/deepseek-原版.html      内容源（DeepSeek 出的整页速记）
tools/split_site.py        把源文件拆成 7 章 + 导航，生成 index.html
tools/deploy.py            Contents API 推送（本机 git push 常被网络重置）
index.html                 生成物，勿手改
exams/模拟卷一.html         试卷
drafts/                    早期自写的详版草稿，未上线
```

改内容：改 `源/deepseek-原版.html` → `python tools/split_site.py` → `python tools/deploy.py`。