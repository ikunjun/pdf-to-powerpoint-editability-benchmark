# 只有 PDF，怎么在 WPS 里改表格中的一个数字

手里只有 PDF，最实用的验收办法是亲手改一格，保存，再关掉重新打开。用这份四页测试文件，整个操作只需要看第二页。

## 先拿到可编辑的 PPTX

下载测试 PDF，转换成 PPTX 后用 WPS 演示打开。跳到第二页，找到 Folders 这一行，在库存数字 42 上双击。如果光标能进入单元格，就把 42 改成 57。双击后如果选中的是整张图片，这一格的内容还没有转换成可编辑对象。 [原始 PDF 和测试资料](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/releases/tag/v1.0.0)

把改好的文件另存一份，关闭，再打开这份新文件。核对 Folders 的库存是否仍为 57，也看一下同一行和相邻行。公开样本在 WPS 保存后重新打开，只有这一格的值发生了变化。 [已经改过的 PPTX](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/blob/main/table-edited-in-wps.pptx) · [43 秒操作录像](https://www.youtube.com/shorts/KjhVuVIT2_I)

## 图表和扫描件也要分别检查

同一份测试里，三款工具都保留了可编辑的表格，柱状图上的数字也都能作为文字编辑。要改柱子的高度，还得检查能否打开图表的数据编辑界面。这三个输出中都没有原生 PowerPoint 图表。

第四页的原始内容是一张图。Smallpdf 和 iLovePDF 在这次测试中把图里的句子恢复成了可编辑文字，SlideFromPDF 保留的是图片。如果你接到的是扫描课件，可以先挑一页试转，确认能选中并改动你需要的那句话，再决定怎么处理整份文件。 [中文实测和完整结果](https://slidefrompdf.top/guides/pdf-to-powerpoint-converter-test/zh-cn)

测试由 SlideFromPDF 团队整理，SlideFromPDF 也是三款被测工具之一。本文写作使用了 AI 辅助，原始文件和改后的结果可以下载核对。
