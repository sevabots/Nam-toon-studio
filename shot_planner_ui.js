(function (root) {
    function updateShotFraming(shot, framing, promptField) {
        shot.framing = framing;
        shot.keyframe_prompt = framing + ', ' + shot.subject;
        promptField.value = shot.keyframe_prompt;
    }

    function includeShotPlan(payload, shots) {
        payload.shotPlan = shots.map(shot => ({ ...shot }));
        return payload;
    }

    const api = { updateShotFraming, includeShotPlan };
    if (typeof module !== 'undefined' && module.exports) module.exports = api;
    root.ShotPlannerUI = api;
})(typeof window !== 'undefined' ? window : globalThis);
