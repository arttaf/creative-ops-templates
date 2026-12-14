# Workflow: Asset Handoff

## Goal
Deliver approved assets so the recipient can use them immediately, with nothing missing and nothing to chase.

## Trigger
The final approver approves the deliverable.

## Inputs
- Approved final files and source files
- Approval record
- `templates/asset-handoff-checklist.md`

## Steps
1. Export all required formats and sizes.
2. Rename every file per `docs/naming-convention.md`; run `scripts/asset_naming_check.py` on the folder.
3. Record fonts and third-party licenses.
4. Write short usage notes.
5. Upload to the agreed shared location.
6. Send the handoff message with the location and the checklist.
7. Recipient confirms access and completeness.
8. Archive working files and schedule the retro.

## Roles
- **Creative lead:** prepares and delivers.
- **Recipient:** confirms receipt.
- **Requester:** informed on completion.

## Output
A complete, named, documented asset package in the shared location with recipient confirmation.

## Review points
- After step 2: naming check passes with no failures.
- After step 6: checklist is complete.
- After step 7: recipient confirms. No confirmation, no closure.
