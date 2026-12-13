# IndexTTS 2.5 for Colab T4

同一个入口给 Dot、Muse 或其他 Agent 用。只跑 IndexTTS 2.5；不用每次重找依赖、模型和工作台。省的是部署与交接时间，不是推理加速。

## 跑起来

1. [直接在 Colab 打开 T4 笔记本](https://colab.research.google.com/github/sumerene/colab-index-tts-2.5/blob/main/IndexTTS-2.5-T4.ipynb)。也可以下载 [可编辑笔记本](IndexTTS-2.5-T4.ipynb) 后上传。连接前看一眼运行时：必须写着 **T4**。如果页面显示 A100、L4 或 CPU，在「运行时 → 更改运行时类型」手动选 T4。拿不到 T4 就停，不升级、不改用别的卡。
2. 顺序运行 1–4，每一步出现 `[OK]` 再继续。第 3 步会下载约 5 GB 模型及辅助文件，换一台运行时要重新安装、下载。
3. 打开第 4 步输出的 Colab 原生工作台链接。用内置 **Sage**、中文、**Match Voice**，先合成「你好，这是一次语音合成测试。」看到成品时长并下载或在本机试听确认，再上传参考音色。只看到首页不算通过。
4. 若加「描述语气」后遇到显存不足，先切回 **Match Voice**、缩短文本再试，别换卡。工作完后用「运行时 → 断开连接并删除运行时」释放 GPU；下次重新执行 1–4。

**交接时只记三项**：实际 GPU、测试是否生成可播放音频、失败时完整错误。工作台只通过当前 Colab 账号的原生代理访问；不要转发临时代理地址。不要把账号、令牌、私人原声、成品或带输出的笔记本提交到仓库。

## 来源与验收

- 改自 [boltguo/colab](https://github.com/boltguo/colab/blob/ee5d45c274eadea11b8b128d46aaa855c573b98a/notebooks/indextts-2.5/IndexTTS_2.5.ipynb)，Apache-2.0。保留上游应用发布包的版本与 SHA-256 校验，以及原生代理；引擎及模型使用上游锁定版本，各自许可见上游。
- 基线版本已在 Colab Tesla T4 14.6 GiB 生成约 3 秒 Sage 中文 MP3。这个共享版本补正了两处 Colab GPU 元数据、在每一步拦截错误 GPU，并固定使用上游的非 BF16 路径。**这些改动做了静态和模拟检查，尚未在全新的 T4 运行时复跑。** 不把基线结果当成共享版的实际运行记录。
- 本地轻量检查：`python -m unittest discover -s tests -v`（只需标准库，不调用 GPU 或网络）。实际验收仍以第 3 项音频结果为准。
