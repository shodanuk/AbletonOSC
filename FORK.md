# AbletonOSC — shodanuk fork

This fork extends upstream [ideoforms/AbletonOSC](https://github.com/ideoforms/AbletonOSC)
with three new endpoints for writing to Ableton Live's Arrangement view.
They expose existing Live Object Model methods that upstream doesn't
surface as OSC handlers.

## What's added

All additions live in `abletonosc/track.py`. Three endpoints, no other
changes:

| Endpoint | Parameters | Action |
|---|---|---|
| `/live/track/duplicate_clip_to_arrangement` | `track_index`, `slot_index`, `time_beats` | Copy a Session-view clip onto the Arrangement timeline at the given time (in beats from arrangement start). Wraps `Track.duplicate_clip_to_arrangement()`. |
| `/live/track/delete_arrangement_clip` | `track_index`, `arrangement_clip_index` | Delete one arrangement clip by its index in `track.arrangement_clips`. Wraps `Track.delete_clip()`. |
| `/live/track/clear_arrangement` | `track_index` | Delete all arrangement clips on the track. Convenience wrapper around iterated `Track.delete_clip()`. |

## Why

Building a tool — [mixcloud/ableton-coproducer](https://github.com/mixcloud/ableton-coproducer) —
that programmatically constructs arrangements from a producer's
Session-view loops. Doing this through stock AbletonOSC requires either
(a) recording session clip fires into the arrangement, which is
timing-dependent and brittle, or (b) calling LOM methods directly, which
aren't exposed. These three endpoints close the gap.

## Upstream contribution

I've opened a PR upstream proposing `/live/track/duplicate_clip_to_arrangement`
for inclusion: *[link to PR]*. The delete/clear endpoints could follow
in a separate PR if there's interest. If everything lands upstream, this
fork becomes unnecessary.

## Maintenance

I rebase against upstream master periodically. Changes are confined to
`track.py` and limited to surfacing existing Live API methods — no
behavioural changes, no new dependencies.

## Installation

Same as upstream — clone into Live's Remote Scripts folder:

```bash
cd ~/Music/Ableton/User\ Library/Remote\ Scripts/
git clone https://github.com/shodanuk/AbletonOSC.git AbletonOSC
```

Then enable as a Control Surface in Live's preferences:
**Preferences → Link / Tempo / MIDI → Control Surface → AbletonOSC**.

Verify by tailing the log:
```bash
tail "~/Music/Ableton/User Library/Remote Scripts/AbletonOSC/logs/abletonosc.log"
```
Look for `AbletonOSC: Listening for OSC on port 11000`.

## Manual verification of the additions

```bash
cd ~/Music/Ableton/User\ Library/Remote\ Scripts/AbletonOSC/
./run-console.py
>>> /live/track/duplicate_clip_to_arrangement 0 0 0.0
>>> /live/track/duplicate_clip_to_arrangement 0 0 16.0
>>> /live/track/clear_arrangement 0
```

Tab to Arrangement view in Live. The first two commands should place two
copies of track 0 / slot 0's clip at bar 1 and bar 5; the third clears
them.

## License

Inherits MIT from upstream.
