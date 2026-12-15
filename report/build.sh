#!/bin/sh
# 编译《软件工程 1》课程设计报告：三遍 XeLaTeX 刷新目录与交叉引用，再由 xdvipdfmx 生成 PDF。
set -eu
cd "$(dirname "$0")"
for pass in 1 2 3; do
    xelatex -no-pdf -interaction=nonstopmode -halt-on-error tjumain.tex > /dev/null
done
xdvipdfmx -q -o tjumain-build.pdf tjumain.xdv
mv tjumain-build.pdf 3024232129_李承文.pdf
echo "编译完成：3024232129_李承文.pdf"
