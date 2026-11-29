from functools import wraps
import numpy as np
import torch
import mindspore
from mindspore import Tensor
from transformers.models.llama import modeling_llama as tc
from transformers.models.llama.configuration_llama import LlamaConfig as TcConfig
from mindnlp.models.llama import llama_hf as ms
from mindnlp.models.llama.llama_hf_config import LlamaConfig as MsConfig
SEQ_LEN, HIDDEN, HEADS = 128, 128, 8
RUN_FULL_MODEL = False  # full model test is slow
msConf = MsConfig(max_position_embeddings=SEQ_LEN, hidden_size=HIDDEN, num_attention_heads=HEADS)
tcConf = TcConfig(max_position_embeddings=SEQ_LEN, hidden_size=HIDDEN, num_attention_heads=HEADS)
posItIonIds = np.array([np.arange(SEQ_LEN), np.arange(SEQ_LEN)])
def testFun(func):
    @wraps(func)
    def wrapper():
        print(f'\n-------------test {func.__name__} ---------------\n')
        func()
        print(f'\n-------------pass!! {func.__name__} ---------------\n')
    return wrapper
# copy torch weight into mindspore model, so both model have same parameter
def copyParams(msModeL, tcModeL):
    msModeL.set_train(False)
    ptDIct = tcModeL.state_dict()
    for key, param in msModeL.parameters_and_names():
        data = Tensor(ptDIct[key.replace('embedding_table', 'weight')].detach().numpy())
        data.set_dtype(param.dtype)
        param.set_data(data)
def compare(msOut, tcOut, toL):
    assert np.allclose(msOut.asnumpy(), tcOut.detach().numpy(), toL, toL)
# output[1] is past key value of every layer
def compareCache(msOut, tcOut, toL=1e-4):
    assert len(msOut[1]) == len(tcOut[1])
    for msLayer, tcLayer in zip(msOut[1], tcOut[1]):
        for msKv, tcKv in zip(msLayer, tcLayer):
            compare(msKv, tcKv, toL)
# attention and decoder layer take hidden state + position id
def runHIdden(tcCLass, msCLass):
    tcModeL, msModeL = tcCLass(tcConf), msCLass(msConf)
    copyParams(msModeL, tcModeL)
    hIdden = np.random.randn(2, SEQ_LEN, HIDDEN)
    msOut = msModeL(Tensor(hIdden, mindspore.float32), position_ids=Tensor(posItIonIds, mindspore.int64))
    tcOut = tcModeL(torch.tensor(hIdden, dtype=torch.float32), position_ids=torch.tensor(posItIonIds, dtype=torch.int64))
    compare(msOut[0], tcOut[0], 1e-5)
# model with head take token id only
def runHead(tcCLass, msCLass):
    tcModeL, msModeL = tcCLass(tcConf), msCLass(msConf)
    copyParams(msModeL, tcModeL)
    tokens = np.random.randint(0, 100, (2, SEQ_LEN))
    msOut = msModeL(Tensor(tokens, mindspore.int32))
    tcOut = tcModeL(torch.tensor(tokens, dtype=torch.int32))
    compare(msOut[0], tcOut[0], 1e-4)
    compareCache(msOut, tcOut)
@testFun
def testAttentIon():
    runHIdden(tc.LlamaAttention, ms.LlamaAttention)
@testFun
def testMLP():
    tcMLP, msMLP = tc.LlamaMLP(16, 64, 'silu'), ms.LlamaMLP(16, 64, 'silu')
    copyParams(msMLP, tcMLP)
    tcMLP.eval()
    x = np.random.randint(0, 10, (2, 16, 16))
    compare(msMLP(Tensor(x, mindspore.float32)), tcMLP(torch.tensor(x, dtype=torch.float32)), 1e-5)
@testFun
def testDecoderLayer():
    runHIdden(tc.LlamaDecoderLayer, ms.LlamaDecoderLayer)
@testFun
def testModeL():
    tcModeL, msModeL = tc.LlamaModel(tcConf), ms.LlamaModel(msConf)
    copyParams(msModeL, tcModeL)
    tokens = np.random.randint(0, 100, (2, SEQ_LEN))
    msOut = msModeL(Tensor(tokens, mindspore.int32), position_ids=Tensor(posItIonIds, mindspore.int64))
    tcOut = tcModeL(torch.tensor(tokens, dtype=torch.int32), position_ids=torch.tensor(posItIonIds, dtype=torch.int64))
    compare(msOut[0], tcOut[0], 1e-4)
    compareCache(msOut, tcOut)
@testFun
def testCausaLLM():
    runHead(tc.LlamaForCausalLM, ms.LlamaForCausalLM)
@testFun
def testSequenceCLassIfIcatIon():
    runHead(tc.LlamaForSequenceClassification, ms.LlamaForSequenceClassification)
testAttentIon()
testMLP()
testDecoderLayer()
if RUN_FULL_MODEL:
    testModeL()
    testCausaLLM()
    testSequenceCLassIfIcatIon()
