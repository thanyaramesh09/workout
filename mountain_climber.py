import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function MountainClimber() {
  return (
    <WorkoutDetector
      exerciseName="Mountain Climber"
      feedbackMessages={{
        start: "Start mountain climbers! Fast pace!",
        move: "Keep alternating your legs!",
        end: "That’s intense! Great job!",
      }}
    />
  );
}
