#循环的四个组成部分
number = 1  # 初始化起始编号
while number <= 4:  # 判断继续条件
    print(f"巡检{number}号传感器")  # 循环体：显示提示
    number = number + 1  # 循环体：更新编号
# 初始化（initialization）：第1行准备起始编号，进入循环前只执行一次
# 继续条件（condition）：第2行每轮前判真假，决定是否继续重复
# 循环体（loop body）：第3～4行缩进4格，完成任务并更新状态
# 迭代（iteration）：循环体每执行一轮，称为一次迭代

#观察循环状态的逐轮推进
number = 1
while number <= 4:
    print(f"【进入本轮】number为{number}，巡检{number}号传感器")
    number = number + 1
    print(f"【本轮末尾】number更新为{number}")
    print("---")
print(f"【离开循环】最终number为{number}")
# 循环状态：各轮之间不断更新的number取值
# 轮数与判次：循环体执行4轮，继续条件判断5次
# 退出定格：离开时number停在使条件为False的5

# while语句与控制流回传
# 解释器严格遵循“先判断、后执行、再回传”的控制流次序：
# 1.先判断条件
# 每次进入前先求继续条件，为真才进入循环体
# 2.执行循环体
# 依次运行缩进4格的语句，完成本轮并更新状态
# 3.回传或离开
# 折返while行重判；一旦为假立即离开循环
# 入口处先判真假：只要某次条件为False，循环体立即停止执行。

#零轮执行与循环体缩进范围
number = 1
while number <= 4:
    print(f"巡检{number}号传感器")
    number = number + 1
print(f"共巡检{number - 1}个，下一个待检编号为{number}")
# 缩进定边界：仅第3～4行缩进4格属循环体，第5行循环结束后运行一次
# 零轮执行：若初值一开始不成立，循环体一轮也不执行
# 计数隐患：出现零轮时，不能拿number - 1冒充实际巡检个数

# 状态更新出错与无限循环
# 当继续条件始终为True而无法打破时，程序陷入无限循环：
# 错例一：第4行漏掉缩进（停在1）
number = 1
while number <= 4:
    print(f"巡检{number}号传感器")
number = number + 1  # 在循环体外
# 错例二：更新方向写反（越走越远）
number = 1
while number <= 4:
    print(f"巡检{number}号传感器")
    number = number - 1  # 1, 0, -1...
# 终止关键：每轮更新必须朝着打破继续条件的方向推进
# 环境对比：网页框超限自动报停；本地VS Code终端持续刷屏，按Ctrl+C中断

#边界偏移错误与三组测试法
limit = int(input("巡检编号上限："))
number = 1
while number <= limit:
    print(f"巡检{number}号传感器")
    number += 1
print(f"循环结束时number为{number}")
# 边界偏移（off-by-one）：<与<=差1，导致多算或少算一轮
# 三组测试法：用零轮、单轮、多轮验边界

#用重新输入推进状态：问答重试
year = input("Which year was China University of Geosciences founded?\n")
while (year != '1952'):
    year = input("You guessed wrong! Have another try!\n")
print('Congratulations! You guessed right!')
# 循环前初始化：第1行先调用input()读取首次作答
# 输入推进状态：循环体内靠再次调用input()改变year的值
# 直接比较字符串：写!= '1952'而不调int()，输字母或空回车也不会报ValueError

#外卖单份数重填循环
copies = int(input("餐品份数（1至200）："))
while not (1 <= copies <= 200):
    copies = int(input("份数应在1至200之间，请重填："))
print(f"已确认有效份数：{copies}份")
#把上一讲的一次性范围检查升级为可重填入口：填错继续重来，填对使条件变为False即离开。

# while循环检查清单
# 写完或排查任意一个while循环，按以下四项快速核对：
# 核对项	检查要点	                出错时的典型症状
# 初始状态	循环前为所有条件变量赋初值	报NameError或首轮判断偏差
# 缩进范围	循环体语句统一缩进4格   	漏缩进致死循环；多缩进反复汇总
# 终止方向	每轮更新朝着打破条件推进	变量不变或反向，陷入无限循环
# 零轮边界	用零轮、单轮、多轮查<与<=	出现边界偏移错误或零轮错计
# 运行前先过一遍这四项，绝大多数死循环与边界偏移都能当场排除。

#计数器与累加器：四层样品架统计
level = 1
count = 0
total = 0
while level <= 4:
    boxes = level * 2
    total += boxes
    count += 1
    print(f"第{level}层：{boxes}盒，累计{total}盒")
    level += 1
print(f"共统计{count}层，合计存放{total}盒")
# level：控制当前层号（1→4）
# count（计数器 counter）：每处理一层加1
# total（累加器 accumulator）：累计总盒数
# total += boxes：先取旧值加增量再赋回total

# 累加初值0与累乘初值1
# 循环前初值的选取原则：还没算入任何数据时，放哪个数不会把后续结果算偏：
# 累计任务	  初值	单轮更新	       选取理由
# 计数（个数）	0	count += 1	    未处理任何项时为0，每项加1
# 累加（总和）	0	total += x	    0加任何数不变，不偏总和
# 累乘（连乘）	1	product *= x	1乘任何数不变；初值0结果恒为0
# 计算1 * 2 * 3 * 4时必须先令product = 1；习惯性写成0会使乘积始终归零。

# 循环外初始化与循环内误清零
# 初始化语句写在循环外还是循环内，直接决定阶段结果能否向后传递：
# 正确：循环外初始化
level = 1
total = 0
while level <= 4:
    total += level * 2
    level += 1
print(f"合计存放{total}盒")  # 20盒
# 误写：缩进到循环内
level = 1
while level <= 4:
    total = 0            # 每轮清零
    total += level * 2
    level += 1
print(f"合计存放{total}盒")  # 仅8盒
# 右侧后果：每轮开头把上一轮结果重新清零，最终只剩第4层的8盒
# 检查口诀：第k轮结束后，total应保存前k层盒数之和

# 用for与range()按序遍历
for number in range(1, 5):
    print(f"巡检{number}号传感器")
print(f"最后一轮处理的编号为{number}")
# 遍历（traversal）：按顺序逐项取出元素，无需手写初值与加1
# 自动推进：range(1, 5)依次给出1、2、3、4，取完自然结束
# 结束定格：循环后number保留最后取到的4（区别于while的5）
# 体内改值无效：循环体内写number = 99，下一轮仍按range顺序重绑

# range()常见写法与生成序列
# 调用写法	          依次生成	    规则要点
# range(4)	        0、1、2、3	 默认从0起，不含4，共4项
# range(1, 5)	    1、2、3、4	 含起点1，不含停止值5
# range(2, 10, 3)	2、5、8	     每次加3，11越界，末项未必是stop - 1
# range(4, 0, -1)	4、3、2、1	 负步长每次减1，不含0
# range(4, 0)	      空范围	 默认步长+1，首步越界，执行零轮

# 跨步推进、倒计时与空范围实验
for n in range(2, 10, 3):
    print(n, end=" ")
print()

for sec in range(3, 0, -1):
    print(f"倒计时{sec}秒")

for empty_item in range(4, 0):
    print("这一行不会输出", empty_item)
# 第1段（正步长）：每次加3，11越界即停，末项未必是stop - 1
# 第2段（倒计时）：显式写负步长-1，到0之前结束
# 第3段（空范围）：漏写-1默认步长+1，静默执行零轮

# 直接遍历一组现成数据
orders = [18.5, 25.0, 12.0, 31.5]
count = 0
total = 0.0
for amount in orders:
    count += 1
    total += amount
print(f"共核算{count}单，营业额合计{total:.2f}元")
# 列表数据：方括号[...]组织多笔订单金额
# 直接遍历：for逐项取出amount，无需维护下标
# 扩展省心：增删列表元素，统计代码一字不改
# 列表的更多用法将在后续章节系统学习，此处先体会“有现成数据时直接逐项取值”的简洁。

# while循环与for循环的比较与选用
# 比较维度	   while循环	                    for循环
# 重复依据	每轮开头判条件表达式	        依次从range或序列取下一项
# 状态推进	手动初始化、手动更新	        自动绑定下一项，免手写步进
# 结束变量	停在使条件为False的值（如5）	保留最后取到的元素（如4）
# 典型场景	动态条件、交互重填	            整数范围、现成数据序列
# 常见误区	漏更新或漏缩进致死循环	        混淆range()不含stop
# 选用原则：按序遍历范围或现成数据优先选for；继续与否依赖动态条件或输入时选while。

# break与continue的跳转去向对比
# 两者都立即跳过本轮剩余语句（部分执行同样算一次迭代），但跳转目的地截然不同：
# break：立即离开所在循环，执行循环后语句
# continue：留在循环内，直接折返进入下一轮
# 口诀：“找到即停”用break，“略过当前异常项、继续看后面”用continue。

# 用break在命中目标后提前结束
codes = ["S-01", "S-02", "", "S-04"]
position = 0
missing_at = 0
for code in codes:
    position += 1
    if code == "":
        missing_at = position
        break
    print(f"第{position}通道已核对：{code}")

if missing_at > 0:
    print(f"第{missing_at}通道漏填编号，暂停后续核对")
else:
    print(f"全部{position}个通道编号齐全")
# 命中即停：第3轮遇""记下位置并立即break，放弃后续"S-04"
# 未命中分支：无空项时missing_at为0，离开后走else
# 适用边界：只找第一个漏填才用break；列出全部不能用

# 用continue略过当前项与while陷阱
# for中用continue（安全）
codes = ["S-01", "", "S-03", "S-04"]
valid_count = 0
for code in codes:
    if code == "":
        continue
    valid_count += 1
    print(f"有效编号：{code}")
print(f"共列出{valid_count}个有效编号")
# 警惕：while中跳过状态更新
n = 1
while n <= 4:
    if n == 2:
        continue  # 跳过下方n += 1
    print(n)
    n += 1        # n永远卡在2
# 核心差异：for遇continue仍自动取下一项；while折返条件判断，易跳过更新变死循环
# 安全守则：在while中使用continue，务必确认折返前已更新状态

# while True与结束标记录入
count = 0
total = 0.0
while True:
    text = input("输入读数（q结束）：")
    if text == "q":
        break
    reading = float(text)
    count += 1
    total += reading
print(f"共录入{count}条有效读数，总和为{total:.1f}")
# 1.读入原始文本 text = input(...)
# 2.遇结束标记 "q" → 立刻break
# 3.转float并更新count与total
# 结束标记（sentinel value）：约定"q"结束
# 次序关键：结束判断排在float()与count += 1前，防ValueError与误计数

# 嵌套循环：外层走一步，内层走一圈
for row in range(1, 3):
    for column in range(1, 4):
        print(f"{row}-{column}", end=" ")
    print()
# 嵌套循环（nested loop）：循环体内再套完整循环，处理排×列多层重复
# 执行节奏：外层row走一步，内层column从头完整走一圈（1→2→3）
# 缩进控换行：第3行end=" "同行显示；第4行print()属外层，整排完后换行

# 内层break的作用范围与总执行次数
for row in range(1, 4):
    for column in range(1, 4):
        if column == 2:
            break
        print(f"{row}-{column}", end=" ")
    print(f"（第{row}排内层结束）")
# 作用范围：break/continue只作用于最近一层循环
# 外层照常：第1排在column == 2退出内层后，第2、3排照常执行
# 运算规模：外层m轮 × 内层n轮共m × n次（300×400即120000次）

# 综合实践：编写温度统计程序
# 组合while、for、计数累加与break/continue，编写一个冬季夜间温度交互统计程序：
# 交互录入：从键盘逐条输入温度读数，输入"q"表示本批录入完毕
# 异常过滤：保留-50℃～50℃有效读数，超出范围则提示并跳过
# 汇总输出：输出有效条数、平均温度与最高温度（无有效数据时给出提示）

# 分步实现路线
# 1.过滤异常并求平均：筛掉超限读数、同步累加与防除零
# 2.用None找最高温度：避开全负数初值0陷阱与短路顺序
# 3.整合交互录入程序：接上while True与输入q结束循环
# 先把两个核心功能分别写稳，再自然整合到完整的交互式统计循环里。

# 功能一：过滤异常读数并求平均
readings = [-12, 80, -8]
total = 0
count = 0

for reading in readings:
    if not (-50 <= reading <= 50):
        print(f"读数{reading}超出有效范围，已略过")
        continue
    total += reading
    count += 1

if count > 0:
    print(f"有效记录：{count}条，平均温度：{total / count:.1f}℃")
else:
    print("本次未录入有效温度记录")
# 先过滤再累加：累加与计数都排在continue之后，超限80不入账
# 分子分母一致：total与count对应同一批有效读数
# 防除以零：先判if count > 0:，无有效数据时走else

# 功能二：用None作初值找最高温度
# 陷阱：随手设highest = 0
readings = [-12, -8, -15]
highest = 0
for r in readings:
    if r > highest:
        highest = r
print(highest)  # 错得0而非-8
# 稳妥：用None让首条成基准
readings = [-12, -8, -15]
highest = None
for r in readings:
    if highest == None or r > highest:
        highest = r
print(highest)  # 正确得-8
# 全负数陷阱：设0作初值会盖过-8；用None表示“尚无有效基准”
# or短路求值：首条-12命中左侧True，跳过-12 > None，左右次序不能互换

# 整合思路：每轮循环的三个步骤
# 把两项功能接进while True交互循环，每轮按三步推进（假定除"q"以外均为合法数值）：
# 1.判断是否结束
# 读入text，遇到"q"，立刻break结束录入
# 2.检查是否超限
# 转float查-50～50，超出范围提示并continue
# 3.更新统计结果
# 确认有效后一并更新，total、count与highest

# 先拦后算：结束判断与范围检查排在前面，后面的统计结果天然准确
# 空数据保护：循环结束后先查count > 0再求平均，避开ZeroDivisionError

# 整合实现：交互式温度统计完整代码
total = 0.0
count = 0
highest = None
while True:
    text = input("温度读数（q结束）：")
    if text == "q":
        break
    reading = float(text)
    if not (-50 <= reading <= 50):
        print(f"读数{reading}超出有效范围，已略过")
        continue
    total += reading
    count += 1
    if highest == None or reading > highest:
        highest = reading
# 循环结束后汇总输出
if count > 0:
    print(f"有效记录：{count}条")
    print(f"平均温度：{total / count:.1f}℃")
    print(f"最高温度：{highest:.1f}℃")
else:
    print("本次未录入有效温度记录")
# 第1步：遇到"q"立刻break结束录入
# 第2步：转float并跳过超限读数
# 第3步：一并更新三项统计，循环外判count > 0

# 运行核对与边界测试
# 默认测试：-12、80、-8、q
# 运行结束
# 温度读数（q结束）:-12
# 温度读数（q结束）:80
# 读数80.0超出有效范围，已略过
# 温度读数（q结束）: -8
# 温度读数（q结束）:q
# 有效记录：2条
# 平均温度：-10.0%
# 最高温度：-8.0℃

# 测试输入	             核对重点与预期结果
# -12, 80, -8, q	 略过超限80.0；均值-10.0℃，最高-8.0℃
# -50, 50, q	     核对两端闭界有效；均值0.0℃，最高50.0℃
# 80, q	             无有效记录（count == 0），走else提示
# 直接输入 q	      零条记录，避开ZeroDivisionError
