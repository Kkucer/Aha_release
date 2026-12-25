"""Offline tests against the packaged review API, using synthetic Feishu rows."""

from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(sys.argv.pop(1)) / 'Contents/Resources/app'))
from aha import reminder_import, reminder_judgment as judgment, feishu_actions as policy

STAMP = 1798164073  # 2026-12-25 10:01 Asia/Shanghai
GYM = '大家签署的健身房使用须知电子版同步在这里,请注意健身运动时务必保证安全'
MIXED = '各位同学，会议纪要已经同步，请大家务必在今天17点前提交修改意见，谢谢！'


def messages(*texts):
    return judgment.messages([
        dict(message_id=f'm{n}', actor_id='a', text=text, sent_at=STAMP,
             chat_type='group', chat_name='全体预备研究员', is_owner=False)
        for n, text in enumerate(texts)
    ])


def model_response(text, kind='task'):
    return {'changes': [dict(op='new', kind=kind, text=text, refs=[1],
                             id=None, deadline=None, basis=None, minutes=None)]}


class ReviewTests(unittest.TestCase):
    def review(self, *texts, model=None):
        rows = messages(*texts)
        before = deepcopy(rows)
        with patch.object(judgment.original, '_infer', return_value=model,
                          side_effect=model if isinstance(model, Exception) else None) as infer:
            changes, method = reminder_import.judgment.review(
                Path('.'), rows, STAMP, [], [], use_model=model is not None,
            )
        if model is not None:
            self.assertIn(policy.INBOX_RULES, infer.call_args.args[1])
        self.assertEqual(rows, before)
        return changes, method

    def test_screenshot_local(self):
        self.assertEqual(self.review(GYM), ([], 'local'))

    def test_screenshot_model(self):
        for kind in ('task', 'notice'):
            with self.subTest(kind=kind):
                self.assertEqual(self.review(GYM, model=model_response(GYM, kind)), ([], 'model'))

    def test_unavailable_model(self):
        self.assertEqual(self.review(GYM, model=OSError('offline')), ([], 'fallback'))

    def test_real_signature_request(self):
        changes, _ = self.review('请大家在周五前签署健身房使用须知')
        self.assertEqual(changes[0]['kind'], 'task')
        self.assertEqual(changes[0]['text'], '在12月25日前签署健身房使用须知')

    def test_mixed_deadline(self):
        changes, _ = self.review(MIXED)
        self.assertEqual(len(changes), 1)
        self.assertEqual(changes[0]['kind'], 'task')
        self.assertEqual(changes[0]['deadline'], '2026-12-25 17:00')
        self.assertEqual(changes[0]['text'], '提交修改意见')

    def test_request_after_safety_reminder(self):
        text = GYM + '。请大家提交反馈表。'
        for model in (None, model_response(text), OSError('offline')):
            with self.subTest(model=model):
                changes, _ = self.review(text, model=model)
                self.assertEqual([c['text'] for c in changes], ['提交反馈表'])

    def test_original_report_example(self):
        changes, _ = self.review('大家今天17点前把物理实验报告的最终版上传到课程群，谢谢配合')
        self.assertEqual(changes[0]['text'], '上传物理实验报告的最终版到课程群')
        self.assertEqual(changes[0]['deadline'], '2026-12-25 17:00')

    def test_remove_rationale_but_keep_destination(self):
        text = '各位同学好，由于老师需要统计人数，辛苦大家在明天17点前把报名表提交到群里，谢谢配合！'
        changes, _ = self.review(text)
        self.assertEqual(changes[0]['text'], '提交报名表到群里')
        self.assertEqual(changes[0]['deadline'], '2026-12-26 17:00')

    def test_past_submissions(self):
        for text in ('大家辛苦了，大家提交的报名表已经收齐了，请注意保暖。',
                     '大家提交的申请表已收到，请各位耐心等待。', '大家提交的申请表已全部收齐，请查收。'):
            with self.subTest(text=text):
                self.assertTrue(policy.passive(text))
                self.assertEqual(self.review(text), ([], 'local'))

    def test_context_not_removed_from_bare_request(self):
        text = '大家签署的使用须知电子版同步在这里，请大家下载'
        self.assertEqual(policy.focused(text), text)
        self.assertEqual(policy.title('提交 A（第三版）'), '提交 A（第三版）')

    def test_not_every_qing_is_a_polite_prefix(self):
        self.assertEqual(policy.title('请假前提交材料'), '请假前提交材料')
        self.assertEqual(policy.title('请大家提交申请表'), '提交申请表')

    def test_sparse_refs_and_existing_tasks(self):
        batch = messages(GYM, '请大家提交报名表')
        batch[0]['n'] = 9
        task = dict(op='new', kind='task', text='提交报名表', refs=[2])
        existing = [dict(op=op, id=1, refs=[9]) for op in ('update', 'done', 'cancel', 'seen')]
        self.assertEqual(policy.validate([dict(task, refs=[9]), task, *existing], batch), [task, *existing])

    def test_other_documents_and_greetings(self):
        for text in ('大家之前提交的资料已同步至群文件，请查收', '会议纪要已经同步，供大家参考',
                     '请大家务必注意安全', '大家签署的安全协议电子版同步在这里，请查收。'):
            with self.subTest(text=text):
                self.assertTrue(policy.passive(text))

    def test_do_not_suppress_uncertain_cases(self):
        for text in ('请大家把文件上传到群里', '大家提交报告，注意安全', '文件已同步，请核对后回复',
                     '今晚的会议改到周五', '请务必保证安全并填写登记表', '未签署的同学明天补签',
                     '健身房安全培训明日取消', '文件已同步，请在明天前提交回执', '大家签署的材料还没上传'):
            with self.subTest(text=text):
                self.assertFalse(policy.passive(text))


if __name__ == '__main__':
    unittest.main(verbosity=2)
