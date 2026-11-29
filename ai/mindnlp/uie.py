from pprint import pprint
from mindnlp import Workflow
# extract aspect, opinion word and sentiment from product review
SCHEMA = [{'评价维度': ['观点词', '情感倾向[正向,负向]']}]
texts = ['收到以后就迫不及待的带上了,真的很帅气,做工精细,用料讲究,质量很好', '质量非常好,与卖家描述的完全一致', '非常满意,真的很喜欢,完全超出期望值,发货速度非常快']
Ie = Workflow('information_extraction', schema=SCHEMA, model='uie-nano')
pprint(Ie(texts))
