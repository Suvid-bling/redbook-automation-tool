import requests # type: ignore

json={"note_id":"66128f83000000001a00d1e5","content":"167","at_users":[]}
url ='https://edith.xiaohongshu.com/api/sns/web/v1/comment/post'
headers={'Cookie':'abRequestId=37f9dcfb-4ba3-5fff-913c-4f23d51c6302; webBuild=4.47.1; xsecappid=xhs-pc-web; a1=193d90ea93bholbdjmuw2fjv3zlwtj5pi6pyukimk50000425650; webId=f03508c3d6ba5023ba085e0b168055dc; acw_tc=0a50892117345134389348280eb304b890336d129b7cce69fecf7c18741400; gid=yjqfj8dDdq3Kyjqfj8d0jKT3qDxl1DfV67EJU6TiVhqu1v28E9V2U78884J2K288JqSW8Sjd; web_session=0400697b434c16caf2ac5fdb57354b7b48aac0; websectiga=f3d8eaee8a8c63016320d94a1bd00562d516a5417bc43a032a80cbf70f07d5c0; sec_poison_id=6b77ec1a-1011-4df9-ad6b-3457cce5e4b3; unread={%22ub%22:%226752e875000000000702bde6%22%2C%22ue%22:%22674bd8f3000000000201ab1d%22%2C%22uc%22:23}',
 'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.5845.97 Safari/537.36 Core/1.116.457.400 QQBrowser/13.4.6233.400'}
response = requests.post(url,headers=headers,json=json)