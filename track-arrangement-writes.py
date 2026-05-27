"""
Arrangement-view write endpoints for AbletonOSC.

Copy the snippet below into abletonosc/track.py, immediately after the
existing `track_delete_clip` definition + its add_handler call (around
line 109-113 of upstream master), still inside `init_api()` at the
same indentation as `track_delete_clip`.

These three handlers expose existing Live Object Model methods that
upstream doesn't surface as OSC. No new dependencies, no behavioural
changes to existing endpoints.
"""

# === BEGIN SNIPPET — paste from here ========================================

    # ----------------------------------------------------------------------
    # Arrangement-view writes (fork additions, see FORK.md).
    #
    # `duplicate_clip_to_arrangement` is the primary one — it's the only
    # LOM-supported way to place a clip onto the Arrangement timeline.
    # `delete_arrangement_clip` and `clear_arrangement` round out the
    # surface so client tools can manage what they've written.
    # ----------------------------------------------------------------------

    def track_duplicate_clip_to_arrangement(track, params: Tuple[Any]):
        """Copy a Session-view clip onto the Arrangement timeline at a
        specific destination time (in beats from arrangement start)."""
        clip_index, time_beats = params
        clip_slot = track.clip_slots[int(clip_index)]
        if clip_slot.clip is None:
            self.logger.warning(
                "duplicate_clip_to_arrangement: no clip at slot %d" %
                int(clip_index))
            return
        # Live's LOM signature is duplicate_clip_to_arrangement(Clip, time);
        # passing the ClipSlot directly raises Boost.Python.ArgumentError.
        track.duplicate_clip_to_arrangement(clip_slot.clip, float(time_beats))
    self.osc_server.add_handler(
        "/live/track/duplicate_clip_to_arrangement",
        create_track_callback(track_duplicate_clip_to_arrangement))

    def track_delete_arrangement_clip(track, params: Tuple[Any]):
        """Delete a single arrangement clip by its index in
        track.arrangement_clips."""
        arrangement_clip_index, = params
        idx = int(arrangement_clip_index)
        if idx < 0 or idx >= len(track.arrangement_clips):
            self.logger.warning(
                "delete_arrangement_clip: index %d out of range "
                "(track has %d arrangement clips)" %
                (idx, len(track.arrangement_clips)))
            return
        clip = track.arrangement_clips[idx]
        track.delete_clip(clip)
    self.osc_server.add_handler(
        "/live/track/delete_arrangement_clip",
        create_track_callback(track_delete_arrangement_clip))

    def track_clear_arrangement(track, _):
        """Delete all arrangement clips on this track."""
        # Iterate a snapshot — deletion mutates track.arrangement_clips.
        for clip in list(track.arrangement_clips):
            track.delete_clip(clip)
    self.osc_server.add_handler(
        "/live/track/clear_arrangement",
        create_track_callback(track_clear_arrangement))

# === END SNIPPET — paste up to here =========================================
