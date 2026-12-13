#常用转义序列
#单行字符串字面量不能直接在源码里跨行书写，常见特殊字符通过转义序列表示：
#\n 换行      在单行字面量中表示换行，打印时后续内容折到新的一行
#\t 制表符    留出一段横向制表间隔（相当于按下Tab键），便于对齐栏目
#\\ 反斜杠    在字符串中表示一个反斜杠字符,不再引导后面的字符转义
#\' 单引号    在字符串中表示一个单引号字符
#\" 双引号    在字符串中表示一个双引号字符

#多行字符串字面量
#多行单据可用连续三个双引号或单引号括起，作为多行字符串字面量的边界
second = """取餐号：007
店名：武汉热干面馆
餐品：热干面 x2
备注：少辣、免葱"""
print(second)
#在三引号内部，直接按回车键产生的换行与空格都会进入字符串的值。
#与用\n连接的单行写法能够构造出内容相等的字符序列（==结果为True）。
#注意：如果在开头的"""后面直接按回车，第一行前会多出一个换行符，从而改变字符串内容。

#原始字符串字面量
#在左引号前紧贴字母r构成原始字符串字面量，其中的反斜杠按普通字符保留。
print("C:\\new\\orders")  # C:\new\orders
print(r"C:\new\orders")   # C:\new\orders
#普通字面量写"C:\new\orders"会把\n当作换行符；
#改用双反斜杠\\或前缀r，都能原样印出路径C:\new\orders。
#前缀r只改变源码写法的解释方式，使反斜杠不再触发转义。
#解释完成后得到的对象仍是普通的str字符串，并非新类型。
#书写Windows文件路径等包含反斜杠的文本时，常用原始字符串r"..."或双反斜杠。

#格式化字符串字面量（f-string）
#在左引号前紧贴字母f构成格式化字符串字面量，可在花括号{...}内嵌入表达式并合成为新字符串。
order_id = "007"
copies = 3
total = 2.5 * copies
receipt = f"取餐号{order_id}｜{copies}份｜合计{total:.2f}元"
print(receipt)  # 取餐号007｜3份｜合计7.50元
#区分两处字母f的用途：
#左引号前的f：标明整段字面量采用f-string写法；
#冒号后的.2f：属于格式说明，按定点小数保留2位（不足补零、超过舍入）
#1. 花括号外的普通文字原样保留；
#2. 花括号内的表达式先求值，再按格式说明转换成显示文本填入原位，合成为一段完整的字符串。
#与print()用逗号分隔多个输出项不同，f-string能把文字与计算结果合成为一个字符串保存。

#格式说明与原数值的区分
#花括号中的格式说明只控制新生成字符串的显示格式，不会改写原数值变量。
length = 1.234
label = f"{length:.2f}"
print(label)          # 1.23
print(type(label))    # <class 'str'>
print(length * 1000)  # 1234.0
#label保存的是按两位小数舍入后生成的文本"1.23"；
#原变量length保存的仍是浮点数1.234，乘1000后得出1234.0；
#若先将显示值舍入再代入后续算式，就会引入不必要的舍入误差。
#计算尚未结束时继续使用原数值变量，到展示结果时再用f-string按格式生成文本。

#输入字符与源码写法的区别
#运行期间从键盘读入的字符不会再次当作Python源码解释，全部按普通字符保留
order_id = input("取餐号：")
print(f"已记录[{order_id}]")
#连同双引号键入"007" → 输出已记录["007"]；
#键入2+3 → 原样保存文本"2+3"，不计算加法；
#键入A\nB → 原样保留反斜杠与字母n，不拆成两行；
#在007前后敲空格 → 空格原样留在返回的字符串中。
#源码字面量在运行前由解释器识别语法；input()在运行期间原样读取键盘字符

#转换函数的选择与求值顺序
#后续不再需要原始输入文本时，可以把input()直接放进转换函数的括号内嵌套书写：
copies = int(input("餐品份数："))          # 键入3 -> 转为整数3
unit_price = float(input("每份单价（元）："))  # 键入2.50 -> 转为2.5
total = copies * unit_price
print(f"合计{total:.2f}元")               # 合计7.50元
#嵌套函数调用按由内向外的顺序求值：先读取返回字符串，再转换成数值赋给变量。

#输入—处理—输出的程序结构
#用两处空行把代码分成输入—处理—输出三段，先明确各阶段的职责再组装程序：
order_id = input("取餐号：")
copies_text = input("餐品份数（正整数）：")
price_text = input("每份单价（元）：")
copies = int(copies_text)
unit_price = float(price_text)
total = copies * unit_price
print(f"取餐号{order_id}｜{copies}份｜合计{total:.2f}元")
#若门店改为每单另收2元打包费，只需修改第二段计算公式，输入与输出模板不必改动。

#类型转换错误（ValueError）的定位
#当输入的文本不符合十进制数值书写格式时，转换函数会触发ValueError并停止运行：
copies_text = input("餐品份数：")
print(f"读到的文本为[{copies_text}]")
copies = int(copies_text)  # 触发ValueError
print(copies)              # 不再执行
#输入“3份”时，屏幕先印出了[3份]，说明第一行input()已经成功读入文本；
#报错停在第三行int(copies_text)，因汉字“份”不符合整数写法，第四行不再执行。
#数字前后的空格（如" 3 "）可被忽略，但"3.0"、""和"3份"都会触发ValueError。

#比较表达式与布尔结果
#由比较运算符组成的比较表达式，求值结果只有布尔值True（成立）和False（不成立）。
copies = 3
positive = copies > 0
enough_for_discount = copies >= 10
print(positive, enough_for_discount)  # True False
copies = 12
print(enough_for_discount, copies >= 10)  # False True
#把比较结果赋给变量时，以赋值号=为分界从右往左看：先算右侧比较式，再绑定给左侧变量。
#布尔变量保存的是当时那一次求值的结果；后续改写copies后，旧变量不会自动跟着改变。
#注意区分：单个等号=用于赋值绑定，双等号==用于判断两侧的值是否相等。

#复合条件与逻辑运算符优先级
#仪器借用规定：“有教师签字同意或者现场陪同，并且已完成安全培训”——对比有无圆括号的结果：
approved = True
accompanied = False
trained = False
allowed = (approved or accompanied) and trained
wrong_rule = approved or accompanied and trained
print(allowed, wrong_rule)  # False True
#比较运算符总是先于逻辑运算符求值；逻辑运算符内部优先级依次为not、and、or。
#省去圆括号时，右侧and会先于or结合，使尚未完成培训时wrong_rule也算出了True。
#在同一条件里同时使用and和or时，建议加上圆括号(...)明确标出组合层次。

#对象的真值测试
#普通对象出现在判断真假的位置时，Python按统一的真值测试规则判定（可用bool()查看）：
#False、None、0、0.0、""	False	布尔假、空值None、各类数值0与空字符串均视为假
#-3（非零负整数）   True	数值只要不为0即视为真，不能代表份数大于0
#"0"、" "（非空字符串）   True	字符串只要长度不为0即视为真，不能代替数值判断
#3、"007"  	True	其余非零数值与非空字符串均视为真
#真值测试不等于数据范围检查：判断正整数份数应写出copies > 0，不要简写为if copies

#从左到右的短路求值
#and和or按从左到右执行短路求值：一旦左侧已经能够确定最终真假，就不再计算右侧表达式。
count = 3
total = 8
print(count > 0 and total / count >= 2.5)
#当count为0时，左侧算出False后立即结束求值，右侧除法不再执行，从而避开除以0的错误。
#若颠倒左右顺序，count为0时就会先算除法并触发ZeroDivisionError。
#同理，对于p or q，一旦左侧p为真就会立即返回，不再继续计算右侧q。

#逻辑运算的返回值与常见误写
#and和or并不总是返回布尔值，而是返回决定最终真假的那个操作数本身：
#常见误写：漏掉右侧比较对象
copies = 7
print(copies == 3 or 10)  # 10
#正确写法：两侧都写出完整比较式
copies = 7
print(copies == 3 or copies == 10)  # False
#原因分析：==先于or求值，copies == 3算出False后，or直接返回右侧操作数10；
#由于非零整数10在真值测试中视为真，若写成if copies == 3 or 10:会让任何份数都进入该分支
#判断“变量等于3或10”时，必须在or两侧分别写出完整的比较表达式.

#条件、冒号与缩进代码块
#语句执行的先后次序称为控制流；条件分支用if语句决定一段代码块执行还是跳过：
copies = 20
if copies > 50:
    print("超过50份，请分箱打包")
    print("请加贴分箱标签")
print(f"本单共{copies}份，请核对餐品")  # 仅输出这一行
#if语句的构成与执行
#1. 第一行以关键字if开头，后接条件表达式，行末写英文冒号:；
#2. 下方向内统一缩进（约定4个空格）的语句组成受if控制的代码块；
#3. 条件为假时跳过整个代码块，从下方退回原缩进层级的语句继续往下走。
#行首缩进本身就是Python语法的一部分；同块内缩进不一致会触发IndentationError

#分支路径上的变量赋值
#在分支之后读取某个变量时，需要确认每一条可能走过的路径都已经为该变量赋过值：
copies = -3
if copies > 0:
    total = copies * 2.5
else:
    print("份数必须为正整数")
print(f"合计{total:.2f}元")  # 触发NameError
#为什么会触发NameError
#输入-3时程序跳过if块进入else块，total = ...在这次运行中没有执行，变量total没有被创建。
#离开分支后第6行仍去读取total，运行时触发NameError。
#改法：把第6行print缩进到if块内，只在算出总价的路径上输出。
#不能把“代码里写过赋值语句”当成“每次运行都会执行到那句赋值”。

#if-elif-else多分支结构
#有效订单按份数分三档计价（先默认copies为1～200），可用多分支结构实现多选一：
copies = 20
if copies < 10:
    price = 3.0
elif copies < 50:      # 遇到第一个为真的分支
    price = 2.5
else:
    price = 2.0
print(copies * price)  # 50.0
#elif是“else if”的缩写，后面同样要写条件表达式与冒号。
#解释器从上到下依次检查条件：一旦遇到第一个条件为真的分支，执行对应代码块后就直接离开整条分支链，不再检查后面的elif或else。
#三档优惠：1～9份每份3.00元、10～49份每份2.50元、50～200份每份2.00元。

#嵌套分支与前提条件检查
#在一个分支内部再包含分支称为嵌套分支，可先检查份数范围前提，再对有效订单分档：
copies = 20
if 1 <= copies <= 200:
    if copies < 10:
        price = 3.0
    elif copies < 50:
        price = 2.5
    else:
        price = 2.0
    total = copies * price
    print(f"{copies}份，合计{total:.2f}元")
else:
    print("份数应为1至200")
#最外层（0格）：先用1 <= copies <= 200检查份数范围，拦住0、负数和超上限份数；
#中层（4格）：确认份数合理后选出单价，再共用一步乘法与打印；
#内层（8格）：三档中选出一档赋给price，避免重复写三次输出。
#每向内缩进一层就多满足一层前提条件；若缺少外层检查，-3份也会落入< 10算出负总价。

#外卖单程序（一）：读取输入与空值检查
#前半部分先把份数读作字符串copies_text，用外层if-elif-else依次检查两项输入是否为空：
order_id = input("取餐号：")
copies_text = input("餐品份数：")
if order_id == "":
    print("请填写取餐号")
elif copies_text == "":
    print("请填写餐品份数")
else:
    copies = int(copies_text)  # 两项均非空后再转换
    # 接着核对1～200范围并分档计费
#1. 先判空再转换：没有直接写int(input(...))，即使直接按回车得到空字符串""，也能给出明确提示而不触发报错。
#2. 用elif连接两项检查：若两项都漏填，每次只提示最先遇到的问题。
#只有当取餐号和餐品份数都不是空字符串时，程序才会进入外层else块执行转换。

#外卖单程序（二）：范围检查与分档计费
#后半部分在外层else块内将份数转为整数，先核对1～200范围，再按三档选出单价：
order_id = input("取餐号：")
copies_text = input("餐品份数：")
if order_id == "":
    print("请填写取餐号")
elif copies_text == "":
    print("请填写餐品份数")
else:
    copies = int(copies_text)
    if 1 <= copies <= 200:
        if copies < 10:
            price = 3.0
        elif copies < 50:
            price = 2.5
        else:
            price = 2.0
        total = copies * price      # 三个档位共用一步计算
        print(f"取餐号{order_id}｜{copies}份｜"
              f"单价{price:.2f}元｜合计{total:.2f}元")
    else:
        print("份数应为1至200")
#内层三个分支都只负责确定price，选定后退回同一层级统一计算total并按两位小数输出。
