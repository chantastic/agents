# Agent Night as an editing example

These examples come from chan’s re-edit of the December 2026 WorkOS keynote. Times are elapsed from the start of “Keynote v4 intent”. The review used timeline data, source frames, motion samples, and selected board audio. It did not include continuous playback of the finished edit or audience analytics.

## Choices to repeat

- **00:00 · Start on the idea.** The board audio begins with “Almost exactly a year ago, Opus 4.5 came out.” The balcony supplies the setting while the talk gets underway. Even the invitation to get started was dispensable.
- **15:40 and 19:14 · Match a fade.** Two short camera-to-slide dissolves coincide with the deck emerging from black. Other fades occur entirely within the slide feed. They need no extra transition.
- **34:11 · Let viewers play along.** The graph gives way to a photograph of a young Marc Andreessen. Keep the photograph visible while the audience works out the answer, then return to the speaker. The quiz is a reason to hold.
- **37:15 · Make the URL readable.** The speaker invites viewers to visit agentauth.com. Show it full-screen during the invitation, go back to the room for the close, then dissolve to the URL under applause.

## Suggested refinements from the review

These are proposed alternatives to the reviewed cut. The timeline was left intact.

- **23:02–23:11 · Follow the new subject.** Use the balcony for the question about attending Init. Around 23:08 the speaker raises a stopwatch. Cut to the tight camera as it comes up so the viewer can see what “these things” means. The reviewed edit waits until 23:11.
- **23:42–23:52 · Hide the slider turn.** The balcony camera reverses around 23:46. Stay tight through the story about ordering more devices, then go wide on the giveaway announcement and keep the real cheer. Check the continuous movement across the adjacent balcony clips.
- **26:14–26:27 · Protect the demo payoff.** Keep PiP through authorization, show the red spoof page unobstructed when it appears, then use the synchronized view from behind the crowd. Return to the feed as the presenter explains the consequence. The room shot alone leaves heads in front of the result.

## What the numbers measured

The archived import and chan’s revision used the same multicam source. These figures describe that pair of edits only.

| Observation | Interpretation |
| --- | --- |
| V1 changed from about 61% tight to 37% tight, 18% stage wide, 8% balcony, and 37% slides. | More of the explanation depended on the relationship between speaker and screen. Upper tracks change what the viewer actually sees. |
| Of 72 continuous V1 slide sequences, 67 overlapped exactly one continuous sequence in the import. Of those 67, 19 began earlier, 42 began at the same frame, and 6 began later. 29 ended later, 28 at the same frame, and 10 earlier. | The timing changes are relative to the import. Measure actual clicks, builds, and spoken references separately. |
| The revision retained seven active b-roll placements across the upper tracks. It removed about 40 seconds at 19 internal board-audio joins. | Inspect the purpose of each placement and listen across each join. Source-contiguous razor cuts remove no time. |

## Comparing another edit

1. Confirm the intended baseline and revision. An archive suffix alone cannot establish which version is the original. With the project open, use [dump_timeline.py](../scripts/dump_timeline.py) to take a read-only snapshot. Leave the playhead alone.
2. For two timelines cut from the same multicam source on V1, run the following from the skill directory. Use the actual timeline names and a temporary path for the snapshot.

   ```sh
   python3.12 scripts/dump_timeline.py /tmp/keynote-review.json
   python3 scripts/compare_cuts.py /tmp/keynote-review.json "Original" "Revision"
   ```

3. Treat [compare_cuts.py](../scripts/compare_cuts.py) as a map of V1 edits and board-audio joins. The angle shares and cut counts describe individual segments. The timing section groups contiguous slide segments and excludes runs with zero or multiple original matches. Check slipped or repeated sources by eye. For viewer-facing counts, inspect enabled upper tracks and distinguish full-screen slides from demo PiP.
4. Check the transcript, audio, and frames from the corresponding sources around representative changes and counterexamples. Check fixed background features across slider shots. Listen to opening words and pauses directly. Inspect the actual Resolve grade before inferring a problem from a log source filename.
5. Report recurring choices with their context, exceptions, and confidence. Separate what chan explicitly prefers, what the edit demonstrates, and what you would change. When asked to revise the skill, promote confirmed preferences and keep project measurements here.
