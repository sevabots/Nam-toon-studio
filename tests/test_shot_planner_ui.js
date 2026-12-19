const assert = require('node:assert/strict');
const { updateShotFraming, includeShotPlan } = require('../shot_planner_ui');

const shot = { subject: 'a traveller', framing: 'wide shot', keyframe_prompt: 'wide shot, a traveller', action: 'walks' };
const promptField = { value: shot.keyframe_prompt };
updateShotFraming(shot, 'close-up', promptField);
assert.equal(promptField.value, 'close-up, a traveller');
assert.equal(shot.keyframe_prompt, promptField.value);

const plan = [shot];
const payload = includeShotPlan({ keyframes: { dialogue: [{ time: 0, volume: 1 }] } }, plan);
assert.deepEqual(payload.shotPlan, plan);
assert.notEqual(payload.shotPlan, plan);
assert.notEqual(payload.shotPlan[0], shot);
shot.action = 'turns';
assert.equal(payload.shotPlan[0].action, 'walks');
console.log('shot planner UI regressions: 2 passed');
