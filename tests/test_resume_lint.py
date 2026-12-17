from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_resume  # noqa: E402
import lint_resume  # noqa: E402


class ResumeLintRuleTests(unittest.TestCase):
    def test_rejects_chinese_and_ascii_dashes_in_prose(self):
        sample = (
            "---\n"
            "title: \"test -- ok\"\n"
            "---\n"
            "<p>架构边界——核心精简</p>\n"
            "<p>另一处—破折号</p>\n"
            "<p>ascii -- dash</p>\n"
        )
        issues = lint_resume.lint_resume_text(sample, label="sample.html")
        self.assertEqual([(i.line, i.rule) for i in issues], [
            (4, "no-dash"),
            (5, "no-dash"),
            (6, "no-dash"),
        ])

    def test_rejects_chinese_and_ascii_semicolons_in_prose(self):
        sample = (
            "---\n"
            "title: \"test; ok\"\n"
            "---\n"
            "<p>第一句；第二句。</p>\n"
            "<p>first; second.</p>\n"
        )
        issues = lint_resume.lint_resume_text(sample, label="sample.html")
        self.assertEqual([(i.line, i.rule) for i in issues], [
            (4, "no-semicolon"),
            (5, "no-semicolon"),
        ])

    def test_allows_time_ranges_numeric_en_dashes_and_html_entities(self):
        sample = (
            "---\n"
            "title: \"程泳儒\"\n"
            "---\n"
            "<time datetime=\"2026-02\">2026 年 2 月 — 至今</time>\n"
            "<p>体积 &lt;20 MB，耗时 2–5 小时，命中率 97%。</p>\n"
            "<!-- comment -- with ; ignored -->\n"
        )
        self.assertEqual(lint_resume.lint_resume_text(sample, label="sample.html"), [])

    def test_still_rejects_semicolon_inside_time_element(self):
        sample = "<time>2026 年 2 月；至今</time>\n"
        issues = lint_resume.lint_resume_text(sample, label="sample.html")
        self.assertEqual([(i.line, i.rule) for i in issues], [(1, "no-semicolon")])

    def test_build_resumes_blocks_lint_violations_before_hugo(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            agent = root / "content/.resume/resume-agent.html"
            algo = root / "content/.resume/resume-algo.html"
            agent.parent.mkdir(parents=True, exist_ok=True)
            agent.write_text("<p>非法破折号——拦截</p>\n", encoding="utf-8")
            algo.write_text("<p>正常正文。</p>\n", encoding="utf-8")
            with patch.object(build_resume, "run") as run_hugo:
                with self.assertRaises(lint_resume.ResumeLintError):
                    build_resume.build_resumes(
                        root, {"agent": agent, "algo": algo}, "test-only"
                    )
                run_hugo.assert_not_called()

    def test_repository_resumes_pass_lint(self):
        targets = lint_resume.default_resume_paths(ROOT)
        self.assertGreaterEqual(len(targets), 2)
        issues = lint_resume.lint_resume_files(targets, root=ROOT)
        self.assertEqual(
            issues,
            [],
            "\n".join(issue.format() for issue in issues),
        )


if __name__ == "__main__":
    unittest.main()
