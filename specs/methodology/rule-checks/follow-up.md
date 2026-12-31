## A Follow-up

**Rule.** [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)

### Script Checks

**Records:**
  - **Name:** follow-up-file-valid \
    **Tests:** the whole document conforms to the format in [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up). \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--check-follow-ups`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--add-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--update-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--delete-follow-up`

  - **Name:** follow-up-change-valid \
    **Tests:** a proposed write changes only the selected entries and approved repairs according to [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up). \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--add-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--update-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--delete-follow-up`
