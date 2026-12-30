# SO-ARM101

Robot learning with a Seeed Studio SO-ARM101 Pro pair. The first milestone is to move the black leader by hand and have the white follower mirror it.

## Set up on macOS

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run these commands from the repository root with the arms disconnected.

```sh
uv sync
uv run scripts/check_setup.py
```

The project uses Python 3.12. The check loads LeRobot, the Feetech SDK and PyTorch, then checks for the setup commands. MPS availability is informational. Commit the generated uv.lock on develop after the software check passes so collaborators can reproduce the environment.

## Identify the motors before assembly

| Joint | Black leader, 5 V adapter | White follower, 12 V adapter |
| --- | --- | --- |
| Base rotation | L1 C044 | F1 C047 |
| Shoulder lift | L2 C001 | F2 C047 |
| Elbow flex | L3 C044 | F3 C047 |
| Wrist flex | L4 C046 | F4 C047 |
| Wrist roll | L5 C046 | F5 C047 |
| Gripper | L6 C046 | F6 C047 |

Keep the 12 V supply away from the leader. Verify controller polarity and motor labels before applying power. Configure one servo at a time on each controller before connecting the full chain.

Follow [Seeed's Pro kit instructions](https://wiki.seeedstudio.com/robotics/soarm_physical_ai_course_chapter_6/) for wiring and [LeRobot's SO-101 guide](https://huggingface.co/docs/lerobot/so101) for serial ports and calibration.

## Collaboration

Work on `develop`. Reserve `main` for manual review and publication by the owner. Keep recordings, calibration files and training outputs local.
