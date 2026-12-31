"""Tests for `winbox suspend` — the managedsave guard and error reporting."""

from __future__ import annotations

from winbox.cli import cli


class TestSuspend:
    def test_refuses_when_managedsave_is_blocked(self, runner, mock_env):
        vm = mock_env._vm
        vm.managedsave_blockers.return_value = [
            "host device (hostdev) attached",
            "invariant TSC (invtsc) required",
        ]

        result = runner.invoke(cli, ["suspend"])

        assert result.exit_code == 1
        assert "managedsave is blocked" in result.output
        assert "hostdev" in result.output
        vm.suspend.assert_not_called()

    def test_saves_when_nothing_blocks(self, runner, mock_env):
        vm = mock_env._vm

        result = runner.invoke(cli, ["suspend"])

        assert result.exit_code == 0, result.output
        vm.suspend.assert_called_once_with()

    def test_managedsave_failure_exits_nonzero(self, runner, mock_env):
        vm = mock_env._vm
        vm.suspend.side_effect = RuntimeError("virsh managedsave winbox failed: boom")

        result = runner.invoke(cli, ["suspend"])

        assert result.exit_code == 1
        assert "managedsave failed" in result.output
        assert "boom" in result.output
