# FAICD OTA

NMOS 输入、单端输出的折叠共栅 OTA。当前版本使用理想偏置和 gpdk045 四端 nmos1v、pmos1v。电源 1.2 V，负载 2 pF。实际偏置和压摆率验收待完成。

## 打开工程

在学校服务器已配置 Cadence 和 gpdk045 的图形终端中，从仓库根目录执行

```bash
cd initial
./open.sh &
```

在 Library Manager 中选择 FAIC_Initial。OTA_Core 包含 schematic 和 symbol。TB_DC_AC、TB_STB、TB_SR、TB_Noise、TB_Transient 分别用于工作点与增益、环路稳定性、阶跃、噪声和瞬态增益仿真。

## 批量验证

在 initial 目录中执行以下命令。依赖 Virtuoso IC25.1、Spectre 25.1、gpdk045 v6.0 和 Python 3.9 或更高版本，模型与工具路径按学校服务器设置。

```bash
bash scripts/cad netlist
run=ota_$(date +%Y%m%d_%H%M%S)
python3 scripts/run.py "$run" params/pdf.txt && python3 scripts/measure.py "$run"
```

params/pdf.txt 中 W 表示单指宽度，指数量在原理图中设置，m=1。BN、BP、B1、B2 分别控制 VBN、VBP、VB1、VB2。仿真采用 TT、27 °C。输出保存在本机 results 目录，阶跃斜率按 20%–80% 计算。

## 团队协作

编辑前先拉取最新提交。OA 数据库为二进制文件，同一 cellview 请分工编辑。Check and Save 并关闭编辑器后再提交。新增 cell 或参数文件时在 .gitignore 中逐项放行，并用 git diff --cached --stat 核对。共享 PDK、凭据、仿真输出、备份和本地学习资料均不入库。
