import asyncio
import os


async def clear_screen():
    cmd = 'cls' if os.name == 'nt' else 'clear'
    process = await asyncio.create_subprocess_shell(cmd)
    await process.wait()

header = []
async def print_header():
    print('===================================')
    for h in header:
        print(h)
    if len(header) == 0:
        print('暂无已预选课程')
    print('===================================')

async def add_header(s):
    header.append(s)
async def remove_header(s):
    header.remove(s)


def transform_payload(d: dict) -> dict:
    # 1. 拷贝基础数据
    res = dict(d)

    # 2. 移除指定字段
    remove_keys = [
        "njdm_id_1", "zyh_id_1", "bjgkczxbbjwcx", "sfkgbcx",
        "sfrxtgkcxd", "xkkz_xh", "tykczgxdcs", "xkzgbj",
        "kspage", "jspage", "jxbzb"
    ]
    for k in remove_keys:
        res.pop(k, None)

    # 3. 添加新字段 / 默认值
    res.update({
        "txbsfrl": "0",
        "xkxskcgskg": "0",
        "cdrlkz": "0",
        "cxcykclxxskg": "0",
        "rlzlkz": "1",
        "kch_id": res.get("filter_list[0]", ""),
        "jxbzcxskg": "0",
        "cxbj": "0",
        "fxbj": "0"
    })

    # 4. 调整 gnjkxdnj 位置或直接保持字典无序(JSON本身无序，若对key顺序严格敏感可重建key顺序)
    ordered_keys = [
        "filter_list[0]", "rwlx", "xklc", "xkly", "bklx_id", "sfkkjyxdxnxq",
        "kzkcgs", "xqh_id", "jg_id", "zyh_id", "zyfx_id", "txbsfrl",
        "njdm_id", "bh_id", "xbm", "xslbdm", "mzm", "xz", "ccdm",
        "xsbj", "sfkknj", "gnjkxdnj", "sfkkzy", "kzybkxy", "sfznkx",
        "zdkxms", "sfkxq", "bhbcyxkjxb", "sfkcfx", "bbhzxjxb", "kkbk",
        "kkbkdj", "bklbkcj", "xkxnm", "xkxqm", "xkxskcgskg", "rlkz",
        "cdrlkz", "cxcykclxxskg", "rlzlkz", "kklxdm", "kch_id",
        "jxbzcxskg", "zxgbxkkg", "xklc", "xkkz_id", "cxbj", "fxbj"
    ]

    # 过滤掉不存在的或去重（注意 xklc 前面已有，按实际结构重构）
    final_dict = {}
    for k in ordered_keys:
        if k in res:
            final_dict[k] = res[k]
    # 把漏掉没覆盖进 ordered_keys 的补在后面
    for k, v in res.items():
        if k not in final_dict:
            final_dict[k] = v

    return final_dict