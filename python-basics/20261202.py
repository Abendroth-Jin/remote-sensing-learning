#字符串的序列结构与len()
code = "CS-204"
print(len(code))       # 6个字符
print(len(""))         # 空字符串长度为0
print(len("AI 编程"))  # 空格与汉字各算1个字符
print(len("A\nB"))     # 转义符\n只算1个字符
#序列（sequence）：保留元素先后顺序与位置编号的数据结构；"abc"不等于"cba"
#长度len()：返回字符总个数，空格、标点、汉字和单个转义符各计1个字符
#逐位比较：字符串按从左到右首个不同字符的编码顺序定大小，"10"小于"2"

#思考：为什么"CS-9" > "CS-10"的结果是True，而9 > 10却是False？
print("CS-9" > "CS-10")  # True  比较的是ascii码,9的ascii码是57,1的ascii码是49,所以9>1,所以"CS-9" > "CS-10"为True
print(9 > 10)            # False

#正向索引与负向索引
#正向索引：从左向右以0开始编号，长度为n时末字符索引是n - 1
#负向索引：从右向左以-1表示末字符，-n对应首个字符，免去手算len(s) - 1
#有效范围：只能落在[-n, n - 1]之内；越界或索引空串都会报IndexError

#索引访问与空字符串防线
#读取首尾与正负等价
code = "CS-204"
print(code[0], code[2], code[5])
print(code[-1], code[-4], code[-6])
print(code[-1], code[len(code) - 1])
print(type(code[0]), len(code[0]))
#读入未知文本前先查长度
code = input("请输入课程编号：")
if len(code) == 0:
    print("未输入任何字符")
else:
    print(code[0], code[-1])  # 安全
#末尾写法：code[-1]与code[len(code) - 1]等价，负索引写起来更直观
#空串边界：对空字符串""执行code[0]或code[-1]均会直接触发IndexError
#防护习惯：面对用户输入先检查len(code) == 0，确认非空后再按位取值

#思考：若输入单字符"A"，code[0]和code[-1]分别取出什么？会报错吗？
code = input("请输入单字符：")
if len(code) == 0:
    print("未输入任何字符")
else:
    print(code[0], code[-1])  # 输出A A，不会报错

#切片：一次截取连续片段
code = "CS-204"
print(code[0:2])             # CS（含0不含2）
print(code[3:6])             # 204
print(code[:2])              # 省略起点，默认从0开始
print(code[3:])              # 省略终点，默认取到末尾
print(code[:2] + code[2:])   # 任意k处拼接都还原原串
print(code[0:20])            # 超出范围不会报错，取到末尾即可
print(code[20])              # 报错：索引超出范围
#左闭右开：切片code[start:stop]包含起点、不包含终点，与range()完全一致
#快速算长度：省略步长时，切出子串的长度正好等于stop - start
#无缝衔接：对任意位置k，code[:k] + code[k:]总能完整还原原字符串

#思考：为什么code[0:2]不会把索引2上的连字符"-"也切进去？
#左闭右开，取不到连字符"-"

#切片步长与负步长方向
#1.正步长向右走
#step > 0时默认从左端出发；
#step == 2每隔一个取一位
#2.负步长向左走
#step < 0时默认从右端倒走；
#[::-1]直接得到逆序副本
#3.方向不合返空串
#从起点沿step方向走不到终点，
#结果为空串""且绝不报错
#步长step不能为0，写text[::0]会触发ValueError。
code = "01234567"
print(code[7:1:-2])      #753
print(code[-1:-7:-2])    #753
print(code[-1:-8:-2])    #7531

#切片跨步示例与越界收缩
digits = "01234567"
print(digits[::2])      # 0246
print(digits[1:7:2])    # 135
print(digits[::-1])     # 76543210
print(digits[6:1:-2])   # 642
empty_slice = digits[1:6:-1]
print(f"[{empty_slice}]")  # []
#越界自动收缩：终点超出长度不报错，自动截到末尾
#空串巧观察：套方括号打印f"[{empty_slice}]"最易辨认

#思考：切片digits[0:99]不报错，为何做格式校验时仍应先检查len()？
#切片不报错，不是因为它安全，而是因为它放弃了报告。校验的第一职责是汇报，所以必须用会失败的工具。

#成员判断与直接遍历字符
code = "CS-204"
digit_count = 0
for char in code:              # 直接依次取出每个字符
    if char in "0123456789":   # 用成员判断识别数字字符
        digit_count += 1
print(f"{code}中包含{digit_count}个数字字符")   #输出结果：CS-204中包含3个数字字符
#成员运算符：in与not in检查字符或连续子字符串是否出现，区分大小写
#直接遍历：只需逐个检查字符内容时，优先写for char in text:，简洁不易错
#直白判断：用char in "0123456789"核对数字字符，无需死记字符编码区间

#思考："CS4" in "CS-204"的结果是True还是False？为什么？
#False，因为"CS4"是一个连续子字符串，而"CS-204"中没有这个连续子字符串。

#带位置遍历：range()与enumerate()
#写法一：用range(len(code))按索引取
code = "CS-204"
for index in range(len(code)):
    print(f"{index}:{code[index]}", end=" ")
print()
#写法二：用enumerate()同时取索引和字符
code = "CS-204"
for index, char in enumerate(code):
    print(f"{index}:{char}", end=" ")
print()
#等价输出：两段代码都输出0:C 1:S 2:- 3:2 4:0 5:4，结果完全一致
#清晰优先：enumerate()同时给出索引与字符，省去反复写code[index]的下标读写
#选用原则：只读内容用for char in s；需位置编号用enumerate()

#思考：若希望打印的编号从1而不是0开始，enumerate()可以怎样写？
#可以在enumerate()中指定起始编号，例如：enumerate(code, start=1)

#检查相邻字符与防越界
text = "A007-BB"
for index in range(len(text) - 1):   # 必须减1，止于倒数第二位
    if text[index] == text[index + 1]:
        print(f"索引{index}和{index + 1}连续出现字符{text[index]}")
#成对访问：需要同时读写text[index]和text[index + 1]时，必须借助索引遍历
#终点减1：当index走到末位len(text) - 1时，text[index + 1]会立刻触发IndexError
#短串安全：若字符串长度为0或1，range(len(text) - 1)为空，循环零轮安全跳过

#思考：长度为7的字符串共有多少对相邻字符？range(len(text) - 1)会执行几轮？
#长度为7的字符串共有6对相邻字符，range(len(text) - 1)会执行6轮。

#字符串的不可变性与变量重绑
#不可变性：字符串创建后内容锁定，执行word[0] = "H"直接报TypeError
#构造新串：需要改动内容时，借助切片与拼接"H" + word[1:]造出全新对象
#重新绑定：word = "H" + word[1:]是让变量名改指新对象，旧串并未被改写

#思考：执行fixed = "H" + word[1:]后，原变量word里存的还是"hello"吗？
#原变量word仍然指向原来的字符串"hello"，因为字符串是不可变的，任何修改都会创建一个新的字符串对象，而不会改变原来的字符串。

#方法调用与必须接收返回值
#错例：只调用不接收（原变量纹丝不动）
course = "  cs-101  "
course.strip()       # 新串算完就丢
course.upper()       # 同样没有接住
print(f"[{course}]") # [  cs-101  ]
#正例：接住返回值，并可连续调用
course = "  cs-101  "
clean = course.strip().upper()
print(f"原值：[{course}]")
print(f"新值：[{clean}]")  # [CS-101]
#方法（method）：绑定在特定类型上的专属操作，通过对象.方法()调用且不可省括号
#必须接住：所有字符串方法都返回新字符串而非原地修改，漏接返回值则结果丢失
#方法链：course.strip().upper()从左到右依次对前一步返回的新串继续调用方法

#思考：若不再需要原始输入，怎样把清洗结果直接写回变量course？
#可以直接将清洗结果赋值回原变量course，例如：course = course.strip().upper()，这样course就会指向清洗后的新字符串。

#常用字符串方法速览
#方法	                      主要作用	          返回类型	           使用说明
#strip()	                移除两端空白            str	      不影响内部空白，返回新字符串
#lower() / upper()	        转为全小写或全大写       str	  仅改变字母大小写，返回新字符串
#replace(old, new) 	        将子串old替换为new	    str	      默认替换全部匹配项，返回新字符串
#startswith() / endswith()	判断指定前后缀	        bool	  区分大小写，比手工切片更清晰
#find(sub)	                查找子串首次索引	     int      未找到返-1，需先判断再作索引
#count(sub)	                统计不重叠出现次数	     int	   从左向右不重叠计数
#split()	                按分隔规则拆分文本	     list	   不传参合并连续空白；传分隔符保留空字段
#join(items)	            连接多个文本项	         str	  待连接序列中每一项都必须是字符串 
