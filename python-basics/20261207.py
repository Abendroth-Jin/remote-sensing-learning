#子串查找与find()的-1陷阱
record = "CS-204"
print(record.startswith("CS-"), record.endswith("204"))  # True True
print("aaa".count("aa"))       # 输出1（不重叠统计）
pos = record.find("-")         # 找到返回索引2
missing = record.find("X")     # 未找到返回-1，不报错
if pos != -1:                  # 必须先判断!= -1再切片
    print(f"院系：{record[:pos]}，序号：{record[pos + 1:]}")
#不重叠计数："aaa".count("aa")消费前两个"a"后只剩1个"a"，结果是1而非2
#-1致命陷阱：find()未找到返-1，而-1恰好是合法负索引，直接索引会悄悄取走末字符
#直白替代：只问“有没有包含”而不需具体位置时，直接写"-" in record更清晰

#思考：若不写if pos != -1，直接执行record[record.find("X")]会输出什么？
# 会输出字符串的最后一个字符，因为record.find("X")返回-1，record[-1]就是最后一个字符

#从字符串到元组与列表
record = ("08:00", "ST-01", 21.5)   # 元组tuple：一条固定观测记录，后续不可更改
temps = [21.5, 22.0, 20.8, 23.1]    # 列表list：一组持续更新的读数，后续可以更改

print(len(record), record[0], record[-1])
print(len(temps), temps[1:3], 22.0 in temps)
for value in temps:
    print(value, end=" ")
#同一套规律：len()、正负索引、左闭右开切片、in判断与for遍历在三类序列上完全通用
#更丰富元素：字符串只能装字符，元组与列表可存放数字、字符串等任意Python对象
#核心分水岭：元组与字符串同属不可变序列；列表支持创建后原地增删改

#思考：对元组record做切片record[:2]，返回的是列表还是元组？
print(type(record[:2]))  # <class 'tuple'>

# 字符串、元组与列表特征对比
# 序列类型	    常见写法	       元素类型     能否原地修改	     典型使用场景
# 字符串 str	"CS-204"	     仅单个字符	     不可变	        编号、姓名、日志文本
# 元组 tuple	("ST-01", 21.5)	  任意对象	     不可变	        坐标、固定字段组合
# 列表 list	    [21.5, 22.0]	  任意对象	     可变	        待增删排序的一批数据

# temps = [21.5, 22.0, 20.8, 23.1]
# temps[1] = 22.5    # 列表可直接按索引原地修改元素
# temps[-1] = 23.4   # 同一列表对象内容更新，无需新建列表

# 思考：若把temps改成元组(21.5, 22.0, 20.8, 23.1)，再执行temps[1] = 22.5会怎样？
# 会报错，因为元组不可变，不能进行原地修改。

#单元素元组：逗号才是关键
not_tuple_str = ("CS-101")   # 只是普通字符串！len为6
one_str_tuple = ("CS-101",)  # 末尾有逗号才是单元素元组，len为1
no_paren_tuple = "ST-01",    # 省略括号但留逗号仍是元组

print(type(not_tuple_str), len(not_tuple_str))
print(type(one_str_tuple), len(one_str_tuple), one_str_tuple[0])
# 逗号定身份：圆括号在Python中还用于数学分组，末尾逗号才是构成单元素元组的标志
# 隐蔽错因：漏写逗号把("CS-101")当成元组遍历，for会逐个拆成6个字符
# 空元组特例：空元组写作()，只有0个元素时才不需要逗号

# 思考：遍历("CS-101")和遍历("CS-101",)，for循环各会执行几轮？
# 遍历("CS-101")会执行6轮，因为字符串被视为字符序列
# 遍历("CS-101",)会执行1轮，因为元组包含一个元素

#用序列解包一次性取出各字段
record = ("08:00", "ST-01", 21.5)
time_str, station, temp = record          # 按位置一次性拆开
print(f"时刻{time_str}，站点{station}，温度{temp}℃")
_, only_station, only_temp = record       # 用 _ 占位忽略不需要的项
print(f"站点{only_station}，温度{only_temp}℃")

records = [("08:00", 21.5), ("09:00", 22.8), ("10:00", 24.0)]
for t, value in records:                  # 循环头直接解包
    print(f"时刻{t}：{value}℃")
# 序列解包：右侧元素按顺序赋给左侧多个变量，比写record[0]、record[1]更见名知意
# 数量严匹配：左右两侧个数不相等时，Python会直接报ValueError
# 常见妙用：交换变量a, b = b, a以及for遍历多字段记录时，解包尤为清爽

# 思考：若record有3个元素而左侧只写time_str, station = record，会发生什么？
# # 会报错，因为左侧变量数量与右侧元组元素数量不匹配，Python会抛出ValueError异常。

#元组不可变的边界
station_log = ("ST-01", [21.5, 22.0])   # 索引1存放的是可变列表
print("修改前：", station_log)

station_log[1][1] = 22.8                # 按索引改内部列表，不报错
print("修改后：", station_log)
# 锁的是槽位：元组不可变意味着不能替换station_log[1]指向别的列表对象
# 内部仍可变：若某个槽位里装了列表，通过索引改写该列表内部仍会生效
# 工程约定：当希望一条记录真正只读不可变时，应尽量在元组中只放不可变数据

# 思考：执行station_log[1] = [21.5, 22.8]会成功还是报错？为什么？
# 会报错，因为元组的槽位是不可变的，不能将索引1的元素替换为新的列表对象。

# 列表添加元素与“返回None”陷阱
# 三种添加方式对比
a = [10, 20]
a.append([30, 40])   # 整体当1项加入
print(a)             # 输出[10, 20, [30, 40]]
print(a.append([50, 60]))  # 输出None，append()原地修改不返回新列表
print(a)             # 输出[10, 20, [30, 40], [50, 60]]

b = [10, 20]
b.extend([30, 40])   # 逐个拆开追加
b.insert(1, 15)      # 在索引1处插入
print(b)             # 输出[10, 15, 20, 30, 40]
# 高频踩坑：把append()返回值赋回变量
items = [10, 20]
items.append(30)          # 正确：原地修改
items = items.append(40)  # 误赋值！
print(items)              # 输出 None
# • append对比extend：append把参数整体当单个元素塞进末尾；extend逐项展开追加
# • 原地返None：列表原地修改方法不返回新列表，而是返回None以提醒“已就地改完”
# • 与字符串相反：字符串写s = s.strip()接新串；列表直接写items.append(x)即可

#思考：对比len(a)与len(b)，它们分别等于多少？为什么不一样？
print(len(a))  # 输出3，因为a包含三个元素：10, 20, [30, 40]
print(len(b))  # 输出5，因为b包含五个元素：10, 15, 20, 30, 40

#删除、查找与排序：sort()对比sorted()
minutes = [35, 10, 25]
asc_copy = sorted(minutes)   # 返回新列表
print("原列表未变：", minutes)
minutes.reverse()            # 原地反转
minutes.sort()               # 原地升序
print("原地排序后：", minutes)
minutes.sort(reverse=True)  # 原地降序
print("原地降序后：", minutes)

minutes = [35, 10, 25]
asc_copy = minutes.pop(1)   # 删除索引1的元素并返回
print("被删元素：", asc_copy)    # 输出10
print("删除后列表：", minutes)  # 输出[35, 25]
minutes.remove(25)          # 按值删除25
print("删除25后：", minutes)    # 输出[35]
del minutes[0]          # 按位置删除索引0的元素
print("删除35后：", minutes)    # 输出[]
# 三种删除：pop(i)删并返回值;remove(x)按值删；del按位置删
# 排序选择：保留原序用sorted()；就地排好则调用list.sort()

# 操作                     	原地改	  返回值
# append/extend/insert	     是	      None
# pop(i)	                 是	     被删元素
# remove(x)	                 是	      None
# sort() / reverse()	     是 	  None
# sorted(xs)	             否	    排序后新列表
# count(x) / index(x)	     否	    次数 / 首次索引

#思考：如果只希望临时查看降序排名而不打乱原始记录顺序，应选哪个？
# 应该选择sorted()，因为它返回一个新的排序后的列表，而不会修改原始列表的顺序。
