---
name: publish-video
description: Prepare, proof, publish or verify video releases for chan’s personal social accounts and WorkOS channels. Use for export variants, platform formatting, open captions vs SRT, cross-posting, upload visibility, or publication tracking. Drafting a post or preparing a package does not authorize publication.
---

# Publish video

First determine the requested stage. **Plan, prepare, publish and verify are distinct.** Stop at the requested stage. Keep the approved creative decisions attached to the exact version.

## Plan one release at a time

- Read the project's release notes, tracker and latest instructions. Use an existing tracker when available. For a new release, keep a small table with the project. Keep separate rows for different accounts, formats or visibility on one platform.
- **Use the approved film’s original aspect ratio wherever the requested placement supports it.** Reuse the same export when possible. Only change the canvas when the placement requires it or chan requests it. For required padding, use a soft, blurred extension of the shot behind the entire sharp frame.
- Record the account, destination, public/unlisted/private or scheduled time, exact file and revision, caption treatment and language, cover, copy, mentions and any cross-post setting. Keep the permalink, verification and superseded records alongside. A filename containing a network name can be stale.
- Compare the intended destinations with the explicit list. Flag a likely omission while doing the listed work. Do not add an account, someone else's channel or a team upload on the strength of a prior campaign.
- Respect existing approvals. If one material choice is unresolved, explain the recommendation and tradeoff for that row. Continue unaffected work. Resolve permission and rights issues applicable to the particular release.

## Prepare and proof

For portraits, social formats or subtitle requests, use [Format and caption decisions](references/formats.md). For every release use the relevant items in [Preflight](references/checklist.md).

- Keep the approved master, clean archive and delivery variants distinct. Inspect actual pixels, caption cues, mix and duration. Check full-resolution screens, including the frames before and after scrolls, transitions, focus changes and zooms. If a private detail appears, flag its time without copying it. Fix the source cut and recheck affected outputs before release.
- Compare the opening, quickest exchange, smallest screen detail and end card at phone width against both light and dark feeds. Use the [comparison script](scripts/compare_formats.py) as described in the format guide. A late fix can land in just one version. Reconcile each affected copy before uploading.
- Preserve the approved writing, paragraph breaks and joke timing. Verify each mention on that network against a profile, employer or linked site. Inspect the resolved link. If uncertain, use the proper name. Keep title, description and social copy separate where the product has distinct fields. Preview the collapsed first lines and cover.
- Check current requirements for the specific destination when relevant. For YouTube, distinguish the long-form upload from a Short and check audience, visibility, title, description, thumbnail, subtitles, chapters, playlist and related video as applicable. A public Short and an unlisted master can coexist. Preserve those settings independently.

## Publish and verify

1. Confirm the signed-in identity and destination against the plan. Check existing posts, drafts, scheduled posts and automatic cross-posting. For coordinated WorkOS posts, check the Growth schedule and ownership first. A personal post is separate from an official account.
2. Attach the exact approved file. Confirm its preview, duration, subtitle state, mentions, audience and schedule. If a platform refuses the chosen treatment, keep the draft and resolve that choice. Never silently change the framing, burn in closed captions, or change visibility to get past a failure.
3. Submit once. If the page stalls or the receipt disappears, check the profile, studio, queue or permalink before retrying. Wait for processing or moderation to finish. If the status remains ambiguous, record it as unverified. Deletion is not permission to repost.
4. Verify the live link, rendered copy and tags, playback, cover, captions and intended audience. Check public or unlisted links signed out when possible. A reachable unlisted link alone does not establish its visibility setting. Verify private and scheduled items in the management UI. Disclose any login gate or untested playback.
5. Update the tracker for each outcome, including date, account, actual version, URL, visibility and what was checked. Preserve deleted or superseded rows. Report live links first, then any exceptions. Never equate file transfer with publication.

For an authorized team upload to video.workos.cloud, check existing items with `list_videos` when available. Use `create_video_upload`, transfer the file, then `finalize` and verify processing with `get_video_status` or `get_video_package`. Keep this separate from public distribution.
