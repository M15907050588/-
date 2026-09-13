import asyncio

from bs4 import BeautifulSoup

from utils import *
import time

import execjs
from curl_cffi import AsyncSession

config = {
    'username': '26102060202',
    'password': 'lsxy110258',
}

with open('security.js', 'r', encoding='utf-8') as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

async def main():
    async with AsyncSession(impersonate='chrome146') as session:
        resp = await session.get('https://cas.lsu.edu.cn/cas/login')
        execution = resp.text.split('<input type="hidden" name="execution" value="')[1].split('"/>')[0]
        await session.get(f'https://cas.lsu.edu.cn/cas/kaptcha?time={int(time.time() * 1000)}')

        # 公钥处理
        resp = await session.post('https://cas.lsu.edu.cn/cas/v1/getPubKey', headers={'Accept': 'application/json'})
        data = resp.json()
        modules = data.get('modulus')
        exponent = data.get('exponent')

        encrypted_password = ctx.call("get_cas_pwd", modules, exponent, config['password'])

        resp = await session.post('https://cas.lsu.edu.cn/cas/login', data={
            'username': config['username'],
            'password': encrypted_password,
            'authcode': '',
            'execution': execution,
            '_eventId': 'submit',
            'type': 'zhmm'
        }, allow_redirects=False)
        if resp.status_code != 302:
            raise ValueError('账号密码错误')

        await session.get('https://my.lsu.edu.cn')
        await session.get('https://jwgl.lsu.edu.cn/')

        while True:
            await clear_screen()
            await print_header()
            resp = await session.get('https://jwgl.lsu.edu.cn/jwglxt/xsxk/zzxkyzb_cxZzxkYzbIndex.html?gnmkdm=N253512&layout=default')
            soup = BeautifulSoup(resp.text, 'lxml')
            page_xh = soup.find('input', {'name': 'firstXkkzXh', 'type': 'hidden'}).attrs['value']
            page_id = soup.find('input', {'name': 'firstXkkzId', 'type': 'hidden'}).attrs['value']
            search = input('搜索课程(课程号/课程名称/教学班名称/教师工号):')
            resp = session.post('https://jwgl.lsu.edu.cn/jwglxt/xsxk/zzxkyzb_cxZzxkYzbPartDisplay.html?gnmkdm=N253512', data={
                'filter_list[0]': 'T05020030'
            })



if __name__ == '__main__':
    asyncio.run(main())
