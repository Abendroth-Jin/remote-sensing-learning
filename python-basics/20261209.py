#列表的查找与三种删除方式
scores = [85,92,78,92,60]
print("92出现次数：", scores.count(92),"首次出现索引：", scores.index(92))  # 输出次数与首次索引
last_score = scores.pop()  # 删除末尾元素并返回
secend_score = scores.pop(1)  # 删除索引1的元素并返回
print(f"依次弹出:{last_score}, {secend_score},剩余：{scores}")  # 输出依次弹出元素
scores.remove(92)  # 按值删除92
del scores[0]  # 按位置删除索引0的元素
print("删除后列表：", scores)  # 输出删除后的列表

#文本与列表互转：list()，split()与join()
print("list转换:",list("A,B"))    # 输出['A', ',', 'B']
print("split转换:", "A,B".split(","))  # 输出['A', 'B']
print("join转换:", ",".join(["A", "B"]))  # 输出A,B

print("list转换： ", list("A,B"))
print("按逗号拆分：","A,B".split(","))
fields = "A,,B,".split(",")
print("保留空字段： ", fields)
print("竖线连接：", "|".join(fields))
courses = ["CS-101", "MA-102"]
print("分号连接：", ";".join(courses))
messy=" CS-101 MA-102 "
print("不传参split: ", messy.split())
# 指定分隔符：按每个逗号切分，保留空字段；"分隔符".join(列表)需每项为字符串
# 特殊形式split()：不传参时合并连续空白并去首尾，不产生空字符串

# 读写分离：新建列表收集保留项
raw_scores = [45, 82, 60, 33, 91, 58]
passed = []                     # 准备一个空列表专门存放保留项
for score in raw_scores:        # 原列表只读，绝不改动结构
    if score >= 60:
        passed.append(score)    # 合格项追加进新列表
print("原始成绩：", raw_scores)
print("及格成绩：", passed)
# 读写分离：遍历的raw_scores保持只读不变，所有写入只落在新列表passed上
# 零漏删风险：循环索引与元素位置始终稳定，彻底消除左移跳过的隐患
# 保留原始数据：原始成绩完整留存，便于前后对照核验与后续二次分析

# 避坑：为什么不要边遍历边删除？
# 1.进入本轮前先判界
# for内部维护计数器pos；每轮前判pos < len(numbers)
# 2.取值同时pos立即+1
# 按索引取numbers[pos],并把pos预增1迎下一轮
# 3.删除左移导致漏项
# 删21后23左移到索引1；下轮直接读pos=2跳过23

#用列表推导式简洁构造新列表
celsius = [0.0, 15.5, 22.0, 30.5]
fahrenheit = [round(c * 1.8 + 32, 1) for c in celsius]   # 逐项转换
warm = [c for c in celsius if c >= 20.0]                 # 条件筛选
raw = " cs-101, ma-102 , ,CS-101 "
courses = [p.strip().upper() for p in raw.split(",") if p.strip()]    #
print("华氏温度：", fahrenheit)
print("20℃以上：", warm)
print("清洗后名单：", courses)
print("分号连接：", ";".join(courses))
# 本质等价：列表推导式仍是新建列表的读写分离写法，只是更紧凑直观
# 可读为先：逻辑包含多层嵌套或复杂分支时，仍应写回普通for循环

#列表修改与筛选怎么选？
# 任务场景	            原地修改（改原列表）	    构造新列表（保留原数据）	        选用建议
# 追加 / 拼接与重复	     append() / extend()	     a + b / [0] * 4	      追加用append()，新建用+和*
# 排序与反转	         sort() / reverse()	      sorted(xs) / xs[::-1]	        需对照原序用sorted()
# 筛选 / 剔除元素	     切忌边遍历边remove()	   新建空表append / 推导式	        一律采用读写分离
# 文本与列表互转	            —	                  split() / join()	       区分无参空白与指定分隔符

# 综合实践：课程记录整理与统计
# 综合运用索引、切片、遍历、不可变性与字符串方法，编写课程登记记录整理程序：
# 拆分清洗：将"  cs-204 : Python 3.15 入门  "拆出院系、序号和名称并规范格式
# 前置校验：先排除缺少分隔符、顺序错误、非3位数字序号和空名称等异常
# 分类统计：拼出标准记录后统计字母、数字、空格与其他字符，并做总数守恒校验

# 别名：同一个对象的不同名字
scores = [85,92,78]
shared = scores
scores.append(100)
print("scores:", scores)
print("shared:", shared)
# scores和shared是同一个列表对象的两个名字，修改scores也会影响shared
sliced = scores[:]  # 切片创建新列表
scores.append(60)
print("scores:", scores)
print("sliced:", sliced)
# 别名与切片的区别：别名是同一个对象的不同名字，切片是创建新列表

# 对一维列表做潜复制后分别修改
original = [10, 20, 30]
new = original  # new与original指向同一列表对象
cloned = original.copy()  # cloned是original的浅拷贝，指向不同列表对象
sliced = original[:]  # sliced是original的浅拷贝，指向不同列表对象

cloned.append(40)  # 修改cloned不会影响original
sliced[0] = 99  # 修改sliced不会影响original
print("原列表：", original)
print("clone副本：", cloned)
print("sliced副本：", sliced)
print("new副本：", new)  # new仍然指向original，显示原列表的最新状态
print("是否同一对象：", original is new)
print("是否同一对象：", original is cloned)
print("是否同一对象：", original is sliced)

# 对比==值相等与is身份相同
a = [1, 2, 3, 4]
b = [1, 2, 3]
c = a

print("a==b:", a == b)  # 值不相等
print("a is b:", a is b)  # 身份不同
print("a==c:", a == c)  # 值相等
print("a is c:", a is c)  # 身份相同
print("id相同吗：", id(a) == id(b))  # 身份不同
print("id相同吗：", id(a) == id(c))  # 身份相同
print("id(a):", id(a))
print("id(b):", id(b)) 
print("id(c):", id(c))

# 二维列表的逐行独立复制
matrix = [[1,2],[3,4]]
shallow = matrix.copy()

shallow[0].append(99)    #修改shallow的首行会影响matrix的首行，因为shallow是matrix的浅拷贝，首行仍然是同一个对象
print("shallow: ", shallow)    #显示shallow的值
shallow.append([5, 6])    #修改shallow的结构不会影响matrix，因为shallow是matrix的浅拷贝，shallow和matrix是不同的对象
print("matrix: ",matrix)
print("shallow: ", shallow)
print("首行同一对象吗:",matrix[0] is shallow[0])

independent = [row.copy() for row in matrix]    #independent[0].append(88)    #修改independent的首行不会影响matrix的首行，因为independent是matrix的逐行独立复制，首行是不同的对象
independent[0].append(88)    #修改independent的首行不会影响matrix的首行
print("独立复制后再改,matrix仍为:",matrix)
print("independent为:",independent)

# 综合实践：课程记录整理与统计
# 综合运用索引、切片、遍历、不可变性与字符串方法，编写课程登记记录整理程序：
# 拆分清洗：将"  cs-204 : Python 3.15 入门  "拆出院系、序号和名称并规范格式
# 前置校验：先排除缺少分隔符、顺序错误、非3位数字序号和空名称等异常
# 分类统计：拼出标准记录后统计字母、数字、空格与其他字符，并做总数守恒校验

# 功能一：三关校验与切片拆字段
raw_record = "  cs-204 : Python 3.15 入门  "
text = raw_record.strip()
dash_pos = text.find("-")
colon_pos = text.find(":")
if dash_pos == -1 or colon_pos == -1:
    print("记录缺少分隔符“-”或“:”")
elif dash_pos == 0:
    print("连字符前面缺少院系代码")
elif colon_pos <= dash_pos + 1:
    print("分隔符顺序有误或缺少课程序号")
else:
    dept = text[:dash_pos].strip().upper()
    num = text[dash_pos + 1:colon_pos].strip()
    name = text[colon_pos + 1:].strip()
    print(f"院系：[{dept}]，序号：[{num}]，名称：[{name}]")
# 关口一：查== -1拦住缺失分隔符，防止拿-1当负索引
# 关口二：查dash_pos == 0，排除连字符在开头缺院系
# 关口三：查colon_pos <= dash_pos + 1，排除反序或两分隔符紧邻
# 精准切片：起点加1跳过分隔符，各段再用strip()清空格

# 功能二：核验3位数字课程序号
num = "204"               # 承接上一步拆出的课程序号
num_ok = len(num) == 3    # 先检查长度是否恰好为3
if num_ok:
    for ch in num:
        if ch not in "0123456789":
            num_ok = False
            break         # 发现首个非数字立即停止
print(f"序号[{num}]格式合格：{num_ok}")
# 先筛长度：若序号是"12"，num_ok直接为False，连循环都不必进入
# 逐位核对：长度为3但含字母如"20A"时，遇'A'立刻改标志并break退出
# 单点聚焦：课堂可直接在运行框修改第一行测试"204"、"20A"与"12"

# 课程记录整理完整代码
raw_record = "  cs-204 : Python 3.15 入门  "
text = raw_record.strip()
dash_pos = text.find("-")
colon_pos = text.find(":")
if dash_pos == -1 or colon_pos == -1:
    print("记录缺少分隔符“-”或“:”")
elif dash_pos == 0:
    print("连字符前面缺少院系代码")
elif colon_pos <= dash_pos + 1:
    print("分隔符顺序有误或缺少课程序号")
else:
    dept = text[:dash_pos].strip().upper()
    num = text[dash_pos + 1:colon_pos].strip()
    name = text[colon_pos + 1:].strip()
    num_ok = len(num) == 3
    if num_ok:
        for ch in num:
            if ch not in "0123456789":
                num_ok = False
                break
    if not num_ok or name == "":
        print(f"待核查记录：{num}/{name}")
    else:
        clean_record = f"{dept}-{num}｜{name}"
        letters = digits = spaces = others = 0
        for ch in clean_record:
            if ("A" <= ch <= "Z") or ("a" <= ch <= "z"):
                letters += 1
            elif ch in "0123456789":
                digits += 1
            elif ch == " ":
                spaces += 1
            else:
                others += 1
        print(f"规范记录：[{clean_record}]")
        total = letters + digits + spaces + others
        print(f"守恒校验：{total == len(clean_record)}")
# 左栏把关：先过三关分隔符校验与3位数字核验
# 右栏收尾：拼规范串（全角竖线无空格）并做守恒校验
