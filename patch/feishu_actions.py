"""飞书新事项的保守复核。仅处理有明确语义的完整分句。"""

import re
import unicodedata

INBOX_RULES = """
新任务复核：先在心里回答「本人还欠什么交付？怎样算完成？」再决定是否建 task。
区分已发生的动作与新的要求。「大家签署的须知」「大家提交的材料」描述资料来源，
不能据此要求本人再签或再交。「请」「务必」「注意」本身也不是任务证据。
仅同步已有资料、告知材料收齐、请查收、提醒注意安全或保暖，且不改变安排，返回 {"changes":[]}。
若同一条里还有明确要求，只概括剩下的动作、对象和必要条件，不复述背景和客套话。
例：「大家签署的须知电子版同步在这里，请务必保证安全」无变化；
「会议纪要已同步，请大家提交修改意见」任务为「提交修改意见」。
保留真实的改期、取消和完成证据。不要修改输出格式。
"""

_SPLIT = re.compile(r"[,。;!\n]+")
_COURTESY = re.compile(r"各位(?:同学|老师|成员)?好?|大家好|(?:谢谢|感谢)(?:大家)?(?:配合)?|(?:大家)?辛苦了")
_WELL_WISH = re.compile(
    r"(?:温馨提醒:?)?(?:请|大家|各位同学|务必|一定要|记得|注意)*"
    r"(?:(?:在)?(?:健身|锻炼|运动|出行|上下班|回家|路上|交通|人身|自身|防寒)(?:时|期间)?){0,3}"
    r"(?:务必|一定要|注意|保证|确保|保障)*的?(?:安全|保暖)"
)
_RECEIPT = re.compile(r"(?:请|大家|各位(?:同学)?|注意|及时)*(?:查收|知悉|悉知|周知|耐心等待|静候通知)|(?:仅供|供大家)参考")
_COLLECTED = re.compile(
    r"(?:大家|各位(?:同学)?)?(?:之前|此前|已经|已)?(?:提交|上交|填写|签署|上传|发送)(?:过|好)?的"
    r".{1,40}?(?:已经|已|都)(?:全部|都)?(?:收齐|收到|收到了|收齐了|批改完毕)"
)
_RATIONALE = re.compile(r"(?:由于|因为|为了|为方便).{0,20}(?:统计人数|统一统计|后续安排|汇总信息|整理资料)")
_SHARED = re.compile(
    r"(?P<subject>.{1,70}?)(?:现已|已经|已|现)?(?:同步|分享|上传|发放|发布|发送|发)"
    r"(?:在这里|在这儿|在群里|给大家|到群里|到群文件|至群文件|到本群|如下|了)?"
)
_DOCUMENT = re.compile(r"电子版|附件|文件|材料|资料|文档|纪要|须知|课件|照片|链接|手册|表格|通知书|清单|名单|报告|回执|协议")
_REQUEST = re.compile(
    r"(?<!申)请|麻烦|辛苦|务必|必须|需要|记得|别忘|要求|尽快|负责|帮忙|按时|截止|待|未|不要|不能|还没|将|"
    r"安排|取消|延期|改为|改到|推迟|提前|[0-9]点|\d:\d|(?:天|日|月|周[一二三四五六日])前"
)
_ACTION = re.compile(r"提交|上交|签署|签字|补签|填写|填报|上传|回复|核对|确认|反馈|完成|下载|打印|携带|发送|登记|报名|审批|转发|转交|补交|缴费|领取|归还|修改|检查|阅读|参加|准备|整理|同步")
_DIRECTIVE = re.compile(r"(?:请|麻烦|辛苦|劳烦|各位|全体|大家|务必)")
_LEAD = re.compile(r"^(?:请(?!假|示|求|教|款)|麻烦|辛苦|劳烦|各位同学|各位老师|全体成员|大家|务必|一定要)+")


def _shared(clause):
    match = _SHARED.fullmatch(clause)
    if not match or _REQUEST.search(clause):
        return False
    subject = match['subject']
    if not _DOCUMENT.search(subject):
        return False
    # 「大家签署的…」是定语；「大家签署…」「大家把…上传」仍可能是要求。
    subject = re.sub(r"(?:签署|签字|提交|填写|上传|整理|上交)(?:好|过|完|完毕)?的", "", subject)
    if _ACTION.search(subject) or re.search(r"把|将|我会|我来|你们|帮我", subject):
        return False
    return bool(re.search(r"已|现|了$|在这里$|在这儿$|如下$", clause))


def _clauses(text):
    text = unicodedata.normalize('NFKC', text)
    return [c.strip() for c in _SPLIT.split(text) if c.strip()]


def _background(clause):
    return bool(_WELL_WISH.fullmatch(clause) or _RECEIPT.fullmatch(clause) or _shared(clause)
                or (_COLLECTED.fullmatch(clause) and not _REQUEST.search(clause)))


def passive(text):
    """Unknown clauses always defer to Aha, including conditions and changes of plan."""
    parts = [c for c in _clauses(text) if not _COURTESY.fullmatch(c)]
    return bool(parts) and all(_background(c) for c in parts)


def _standalone(text):
    return (_ACTION.search(text) and not _ACTION.fullmatch(text)
            and not re.search(r'上述|以上|该|此|这份|按要求|附件|原件', text))


def _main_clause(parts):
    remaining = [c for c in parts if not (_COURTESY.fullmatch(c) or _RATIONALE.fullmatch(c) or _background(c))]
    return remaining[0] if len(remaining) == 1 else None


def focused(text):
    """Use an independent request for local extraction, never just a bare fragment."""
    parts = _clauses(text)
    if len(parts) < 2:
        return text
    request = _main_clause(parts)
    if request and _DIRECTIVE.match(request) and _standalone(_LEAD.sub('', request)):
        return request
    return text


def title(text):
    clause = _main_clause(_clauses(text))
    if clause:
        value = _LEAD.sub('', clause)
        value = re.sub(r'^于(?=上传|提交|签署|填写|发送)', '', value)
        if value != unicodedata.normalize('NFKC', text) and _standalone(value):
            return value
    return text


def validate(changes, batch):
    """Use the cited messages, not the model's paraphrase or list positions."""
    rows = {row['n']: row for row in batch}
    result = []
    for change in changes:
        if change.get('op') == 'new' and change.get('kind') in ('task', 'notice'):
            refs = change.get('refs', [])
            if refs and all(n in rows and passive(rows[n]['text']) for n in refs):
                continue
            if change['kind'] == 'task':
                change = dict(change, text=title(change['text']))
        result.append(change)
    return result
