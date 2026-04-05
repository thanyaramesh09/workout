import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function JumpingJack() {
  return (
    <WorkoutDetector
      exerciseName="Jumping Jack"
      upThreshold={160}
      downThreshold={90}
      feedbackMessages={{
        start: "Start jumping jacks! Hands over head!",
        up: "Up and stretch!",
        down: "Back down! Keep it going!",
      }}
    />
  );
}
