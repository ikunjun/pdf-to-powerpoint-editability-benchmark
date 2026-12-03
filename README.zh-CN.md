# PDF 转成 PPT 后，怎么检查哪些内容能改

拿到转换后的 PPTX，先试改一个交付时必须改的地方。例如客户让你把标题里的月份换掉，把光标点到月份中间，改完另存一份，关掉再打开。文字仍然在预期位置，才说明这处改动能留在交付文件里。

我们是 SlideFromPDF 的开发方。下面用一份四页样本说明怎么复测。你可以直接下载我们的转换结果，也可以把同一个 PDF 交给其他工具。

[下载原始 PDF](pdf-to-powerpoint-benchmark.pdf) · [下载转换样例 PPTX](pdf-to-powerpoint-benchmark-slidefrompdf.pptx) · [查看三款工具的对象检查记录](object-results.json)

## 四页各检查一件事

| 页码 | 在 PowerPoint 或 WPS 演示里怎么试 | 怎么判断 |
| --- | --- | --- |
| 1 | 把 `Replace April with May.` 改成 `Replace April with June.`，另存一份并重新打开 | 能把光标点进单词中，改动保存后仍在，说明这句文字可编辑 |
| 2 | 在表格里找到库存数字 `42`，试着单独改这个单元格 | 能进入同一个表格的其他单元格，才说明转换结果保留了表格结构 |
| 3 | 试着单独选中数字 `14`、`23`、`31`，再检查图表能否打开数据编辑界面 | 能改数字只证明标签可编辑。要把数据从 14 改成 20、同时让柱子跟着变，需要能编辑图表的数据系列 |
| 4 | 点击包含 `Room 12 opens at nine.` 的图片，试着只选中这句话 | 如果只能选中或裁切整张图，说明这句在当前 PPTX 里仍是图片的一部分 |

## 这次实际测到了什么

2026 年 12 月 3 日，我们用 SlideFromPDF 公测版、Smallpdf Basic 和 iLovePDF 标准模式转换同一份 PDF。三款都得到了四页。第一页的改字操作都通过了 WPS 演示保存和重开检查。三个结果都含原生表格，图表数字都是文字对象，均没有可改数据系列的原生图表。

第 4 页的输入只含一张图片。Smallpdf 和 iLovePDF 在这次测试中恢复了可编辑文字，SlideFromPDF 保留了原图。这组结果只覆盖一份自制样本和上述模式。遇到低清扫描、复杂图形或特殊字体时，可以先用自己有权处理的文件做同样检查。 [官网中文版与完整对比表](https://slidefrompdf.top/guides/pdf-to-powerpoint-converter-test/zh-cn)

## 用脚本检查返回文件中的对象

从本仓库下载样本和脚本，在同一目录用 Python 3 运行下面的命令。脚本使用标准库，输入应是由这份四页样本转换出的 PPTX。

```sh
python inspect_pptx.py pdf-to-powerpoint-benchmark-slidefrompdf.pptx
```

脚本会逐页报告文字形状、表格、图表和图片，以及样本里的短句和数字是否出现在预期对象中。改完能否重开、有没有跑版，仍需用演示软件检查。 [检查脚本](inspect_pptx.py) · [公开视频](https://www.youtube.com/watch?v=LP7gBWh9F8g&hl=zh-CN)

## 表格改字示例

在 WPS 演示里打开 SlideFromPDF 样例的第 2 页，把 Folders 这一行的库存从 42 改为 57。另存后关闭并重新打开，57 仍在对应的单元格里，其他表格值保持原样。你可以下载修改前后的两份文件，检查同一个单元格。 [修改后的 PPTX](table-edited-in-wps.pptx) · [43 秒中文演示](https://www.youtube.com/shorts/KjhVuVIT2_I)

[在 WPS 演示里改一格表格数字的操作教程](edit-pdf-table-in-wps.zh-CN.md)

## 教师课件复现包

[下载纸桥实验课件样例](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/releases/tag/classroom-v1.0.0)。在 WPS 演示里打开第 2 页，把活动时间表里 Build and test 的 8 分钟改成 10 分钟，再保存并重新打开。压缩包包含原 PDF、转换后的 PPTX、改后文件和截图。
